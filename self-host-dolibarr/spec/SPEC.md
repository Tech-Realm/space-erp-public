# self-host-dolibarr

Self-host Dolibarr ERP/CRM with MariaDB behind localhost (GPL-3.0)

## Goal
A working Dolibarr where we can create a product and a third party, list them and export.

## Steps
1. `bash code/boot_check.sh`.
2. Enable modules Products, Third parties, Invoices, Stock.
3. Create a product; Tools -> Export assistant -> CSV.

## Edge cases
- Dolibarr's install wizard locks itself after first run (install.lock).

## Don'ts
- Don't use :latest.
- Don't expose MariaDB.
