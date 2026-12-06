# Evidence: track-inventory-and-reorder

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check track-inventory-and-reorder`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: erp-selftest
    run: "mkdir -p outcome/out && python3 code/erp.py --db outcome/out/erp.db selftest"
    expect_regex: "RESULT OK"
  - name: create-item-receive-list-export
    run: "rm -f outcome/out/i.db && cd outcome/out && python3 ../../code/erp.py --db i.db item CUP 'Cup' --reorder 2 && python3 ../../code/erp.py --db i.db po Acme CUP:5:100 && python3 ../../code/erp.py --db i.db receive 1 CUP:5 && python3 ../../code/erp.py --db i.db stock && python3 ../../code/erp.py --db i.db export-csv moves | tail -1"
    expect_stdout: "{\"CUP\": 5}"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:56 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.55 |
| 2026-12-04T10:12:03 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.54 |
| 2026-12-04T17:57:24 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.6 |
| 2026-12-04T17:57:25 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.53 |
| 2026-12-04T17:57:26 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 1.65 |
| 2026-12-04T18:09:07 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.71 |
| 2026-12-04T18:09:08 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.86 |
| 2026-12-04T18:09:09 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.84 |

