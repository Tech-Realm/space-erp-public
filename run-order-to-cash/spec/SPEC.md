# run-order-to-cash

Run order-to-cash: confirm a sales order against stock, deliver, invoice and record (partial) payments

## Goal
Every sale reduces stock once, produces one invoice and is marked paid only when fully paid.

## Steps
1. `so CUSTOMER SKU:QTY:PRICE...` (refused if stock is short).
2. `deliver SO` (stock moves out).
3. `invoice SO` -> total.
4. `pay INV AMOUNT` -> remaining; status partial|paid.

## Edge cases
- Overpayment: remaining goes negative -> refund/credit note.
- Cancel after delivery: return moves + credit note.

## Don'ts
- Don't invoice undelivered orders unless it's a prepayment flow.
