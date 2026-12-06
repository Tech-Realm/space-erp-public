# Evidence: self-host-erpnext

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check self-host-erpnext`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: install-script-parses
    run: "bash -n code/install.sh && echo ok"
    expect_stdout: "ok"
  - name: versions-pinned
    run: "grep -c -e 'ERPNEXT_VERSION=v15.128.0' -e 'FRAPPE_DOCKER_REF=' code/install.sh"
    expect_stdout: "2"
rubric:
  - "install.sh ran on a docker host and the setup wizard completed"
  - "Core flow: Item created, listed and exported"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:12:01 | frappe-docker | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T17:57:23 | frappe-docker | default | darwin-a8f040c2 | PASS | 0.34 |
| 2026-12-04T17:57:23 | frappe-docker | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T17:57:23 | frappe-docker | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T18:09:06 | frappe-docker | default | darwin-a8f040c2 | PASS | 0.03 |
| 2026-12-04T18:09:06 | frappe-docker | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T18:09:06 | frappe-docker | default | darwin-a8f040c2 | PASS | 0.05 |

