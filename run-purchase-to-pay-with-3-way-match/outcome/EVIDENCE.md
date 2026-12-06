# Evidence: run-purchase-to-pay-with-3-way-match

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check run-purchase-to-pay-with-3-way-match`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: three-way-match
    run: "mkdir -p outcome/out && python3 code/erp.py --db outcome/out/p.db selftest"
    expect_regex: "billed 10 > received 8"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:26:55 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T10:12:00 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T17:57:22 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T17:57:22 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T17:57:22 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:09:06 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.34 |
| 2026-12-04T18:09:06 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:09:06 | stdlib-sqlite | default | darwin-a8f040c2 | PASS | 0.13 |

