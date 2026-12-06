# self-host-erpnext

Self-host ERPNext v15 with the official frappe_docker stack, pinned and bound to localhost (GPL-3.0)

## Goal
A working ERPNext where we can create an Item, see it in the list and export it.

## Steps
1. `FRAPPE_DOCKER_REF=<commit> bash code/install.sh` clones frappe_docker at a pinned commit and starts pwd.yml with ERPNEXT_VERSION pinned.
2. Open http://127.0.0.1:8080, finish the setup wizard, create an Item, Report view -> Export.

## Edge cases
- pwd.yml is for trials; production uses the compose overrides in frappe_docker docs.
- First boot takes several minutes (site creation).

## Don'ts
- Don't track frappe_docker main unpinned.
- Don't expose MariaDB/Redis.
