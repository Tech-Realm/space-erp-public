# self-host-odoo-community

Self-host Odoo Community 19 with Postgres behind localhost (LGPL-3.0)

## Goal
A working Odoo Community where we can create a product, see it in the list and export it.

## Steps
1. `bash code/boot_check.sh`.
2. Create a database, install Inventory + Sales + Invoicing apps.
3. Create a product, list view -> Export (CSV/XLSX).

## Edge cases
- Enterprise-only apps (e.g. some accounting features) are proprietary: stay on Community modules.

## Don'ts
- Don't use :latest.
- Don't expose Postgres.
