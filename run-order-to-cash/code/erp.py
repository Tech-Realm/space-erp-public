#!/usr/bin/env python3
"""Minimal ERP core: items, stock moves, purchase-to-pay (PO -> receipt -> bill, 3-way match), order-to-cash
(SO -> delivery -> invoice -> payment), reorder report, CSV export. stdlib + sqlite. Money in integer minor units.

usage: erp.py --db F item SKU NAME [--reorder N] | po SUPPLIER SKU:QTY:PRICE... | receive PO SKU:QTY... | bill PO SKU:QTY:PRICE...
       erp.py --db F so CUSTOMER SKU:QTY:PRICE... | deliver SO | invoice SO | pay INV AMOUNT | stock | reorder | export-csv TABLE | selftest
"""
import argparse, csv, io, json, os, sqlite3, sys, time


def db(path):
    c = sqlite3.connect(path)
    c.executescript("""
    create table if not exists items(sku text primary key, name text, reorder int default 0);
    create table if not exists moves(id integer primary key, sku text, qty int, ref text, ts real);
    create table if not exists po(id integer primary key, supplier text, status text);
    create table if not exists po_lines(po int, sku text, qty int, price int, received int default 0, billed int default 0, bill_price int);
    create table if not exists so(id integer primary key, customer text, status text);
    create table if not exists so_lines(so int, sku text, qty int, price int);
    create table if not exists invoices(id integer primary key, so int, total int, paid int default 0, status text);""")
    return c


def lines(specs, with_price=True):
    out = []
    for s in specs:
        p = s.split(":")
        out.append((p[0], int(p[1]), int(p[2]) if with_price else 0))
    return out


def on_hand(c, sku):
    return c.execute("select coalesce(sum(qty),0) from moves where sku=?", (sku,)).fetchone()[0]


def item(c, sku, name, reorder=0):
    c.execute("insert or replace into items values(?,?,?)", (sku, name, reorder)); c.commit()


def create_po(c, supplier, ls):
    pid = c.execute("insert into po(supplier,status) values(?,?)", (supplier, "open")).lastrowid
    c.executemany("insert into po_lines(po,sku,qty,price) values(?,?,?,?)", [(pid, *l) for l in ls]); c.commit()
    return pid


def receive(c, pid, ls):
    for sku, qty, _ in ls:
        ordered, got = c.execute("select qty, received from po_lines where po=? and sku=?", (pid, sku)).fetchone()
        if got + qty > ordered:
            raise SystemExit("over-receipt on PO %s %s: %d > %d" % (pid, sku, got + qty, ordered))
        c.execute("update po_lines set received=received+? where po=? and sku=?", (qty, pid, sku))
        c.execute("insert into moves(sku,qty,ref,ts) values(?,?,?,?)", (sku, qty, "PO%d" % pid, time.time()))
    c.commit()


def bill(c, pid, ls, tol_pct=0.0):
    """3-way match: billed qty <= received qty, billed price within tolerance of PO price. Returns list of exceptions."""
    exc = []
    for sku, qty, price in ls:
        oq, rq, op = c.execute("select qty, received, price from po_lines where po=? and sku=?", (pid, sku)).fetchone()
        if qty > rq:
            exc.append("%s: billed %d > received %d" % (sku, qty, rq))
        if abs(price - op) > op * tol_pct / 100:
            exc.append("%s: price %d != PO %d" % (sku, price, op))
        if not exc:
            c.execute("update po_lines set billed=?, bill_price=? where po=? and sku=?", (qty, price, pid, sku))
    c.execute("update po set status=? where id=?", ("billed" if not exc else "hold", pid)); c.commit()
    return exc


def create_so(c, customer, ls):
    for sku, qty, _ in ls:
        if on_hand(c, sku) < qty:
            raise SystemExit("insufficient stock %s: %d < %d" % (sku, on_hand(c, sku), qty))
    sid = c.execute("insert into so(customer,status) values(?,?)", (customer, "confirmed")).lastrowid
    c.executemany("insert into so_lines values(?,?,?,?)", [(sid, *l) for l in ls]); c.commit()
    return sid


def deliver(c, sid):
    for sku, qty in c.execute("select sku, qty from so_lines where so=?", (sid,)).fetchall():
        c.execute("insert into moves(sku,qty,ref,ts) values(?,?,?,?)", (sku, -qty, "SO%d" % sid, time.time()))
    c.execute("update so set status='delivered' where id=?", (sid,)); c.commit()


def invoice(c, sid):
    total = c.execute("select sum(qty*price) from so_lines where so=?", (sid,)).fetchone()[0]
    iid = c.execute("insert into invoices(so,total,status) values(?,?,?)", (sid, total, "open")).lastrowid
    c.execute("update so set status='invoiced' where id=?", (sid,)); c.commit()
    return iid, total


def pay(c, iid, amount):
    c.execute("update invoices set paid=paid+? where id=?", (amount, iid))
    t, p = c.execute("select total, paid from invoices where id=?", (iid,)).fetchone()
    c.execute("update invoices set status=? where id=?", ("paid" if p >= t else "partial", iid)); c.commit()
    return t - p


def stock(c):
    return {r[0]: on_hand(c, r[0]) for r in c.execute("select sku from items order by sku").fetchall()}


def reorder_report(c):
    return [{"sku": s, "on_hand": on_hand(c, s), "reorder_at": r} for s, r in c.execute("select sku, reorder from items").fetchall() if on_hand(c, s) <= r]


def export_csv(c, table):
    if table not in ("items", "moves", "po", "po_lines", "so", "so_lines", "invoices"):
        raise SystemExit("unknown table")
    cur = c.execute("select * from %s" % table)
    b = io.StringIO(); w = csv.writer(b)
    w.writerow([d[0] for d in cur.description]); w.writerows(cur.fetchall())
    return b.getvalue()


def selftest(path):
    if os.path.exists(path):
        os.remove(path)
    c = db(path)
    item(c, "MUG-01", "Mug", reorder=5); item(c, "TEE-M", "T-shirt M", reorder=3)
    po = create_po(c, "Acme Supplies", [("MUG-01", 20, 300), ("TEE-M", 10, 900)])
    receive(c, po, [("MUG-01", 20, 0), ("TEE-M", 8, 0)])
    try:
        receive(c, po, [("TEE-M", 5, 0)]); raise AssertionError("over-receipt allowed")
    except SystemExit:
        pass
    exc = bill(c, po, [("MUG-01", 20, 300), ("TEE-M", 10, 900)])
    assert exc == ["TEE-M: billed 10 > received 8"], exc
    so = create_so(c, "Rivers Bakery", [("MUG-01", 16, 650), ("TEE-M", 6, 1500)])
    deliver(c, so)
    assert stock(c) == {"MUG-01": 4, "TEE-M": 2}, stock(c)
    iid, total = invoice(c, so)
    assert total == 16 * 650 + 6 * 1500
    assert pay(c, iid, 10000) == total - 10000 and pay(c, iid, total - 10000) == 0
    assert c.execute("select status from invoices where id=?", (iid,)).fetchone()[0] == "paid"
    rr = {r["sku"] for r in reorder_report(c)}
    assert rr == {"MUG-01", "TEE-M"}, rr
    try:
        create_so(c, "X", [("MUG-01", 99, 1)]); raise AssertionError("oversell allowed")
    except SystemExit:
        pass
    print(json.dumps({"stock": stock(c), "invoice_total": total, "match_exceptions": exc, "reorder": sorted(rr)}))
    print("moves_csv_rows=%d" % (export_csv(c, "moves").count("\n") - 1))
    print("RESULT OK")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default="erp.db")
    ap.add_argument("cmd")
    ap.add_argument("args", nargs="*")
    ap.add_argument("--reorder", type=int, default=0)
    a = ap.parse_args()
    if a.cmd == "selftest":
        return selftest(a.db)
    c = db(a.db)
    A = a.args
    r = {"item": lambda: item(c, A[0], A[1], a.reorder), "po": lambda: create_po(c, A[0], lines(A[1:])),
         "receive": lambda: receive(c, int(A[0]), lines([x + ":0" for x in A[1:]])), "bill": lambda: bill(c, int(A[0]), lines(A[1:])),
         "so": lambda: create_so(c, A[0], lines(A[1:])), "deliver": lambda: deliver(c, int(A[0])), "invoice": lambda: invoice(c, int(A[0])),
         "pay": lambda: pay(c, int(A[0]), int(A[1])), "stock": lambda: stock(c), "reorder": lambda: reorder_report(c),
         "export-csv": lambda: sys.stdout.write(export_csv(c, A[0]))}[a.cmd]()
    if r is not None and a.cmd != "export-csv":
        print(json.dumps(r))


if __name__ == "__main__":
    main()
