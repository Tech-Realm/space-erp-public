# Evidence: run-order-to-cash

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check run-order-to-cash`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: order-to-cash-flow
    run: "mkdir -p outcome/out && python3 code/erp.py --db outcome/out/o.db selftest"
    expect_regex: "\"invoice_total\": 19400"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:54 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T10:12:00 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T17:57:22 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T17:57:22 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T17:57:22 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T18:09:04 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T18:09:04 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T18:09:05 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 1.02 |

