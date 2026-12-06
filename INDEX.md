<!-- lp:generated:start -->
# ERP (inventory, purchasing, sales orders, invoicing) (public packs): pack index

Space `erp-public` · category enterprise · visibility public-approved · owner waleed

## enterprise

### run-order-to-cash 1.0.0

Run order-to-cash: confirm a sales order against stock, deliver, invoice and record (partial) payments

Goal: Every sale reduces stock once, produces one invoice and is marked paid only when fully paid.

- path: `run-order-to-cash/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via stdlib-sqlite · reliability 8/8

### run-purchase-to-pay-with-3-way-match 1.0.0

Run purchase-to-pay: raise a PO, receive goods, and hold supplier bills that don't match PO price or received quantity

Goal: We only pay for what we ordered and received, at the agreed price.

- path: `run-purchase-to-pay-with-3-way-match/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via stdlib-sqlite · reliability 8/8

### self-host-dolibarr 1.0.0

Self-host Dolibarr ERP/CRM with MariaDB behind localhost (GPL-3.0)

Goal: A working Dolibarr where we can create a product and a third party, list them and export.

- path: `self-host-dolibarr/`
- keys: DOLI_DB_PASSWORD, DOLI_DB_ROOT_PASSWORD, DOLI_ADMIN_PASSWORD, DOLI_URL_ROOT
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via self-host-docker · reliability 7/7

### self-host-erpnext 1.0.0

Self-host ERPNext v15 with the official frappe_docker stack, pinned and bound to localhost (GPL-3.0)

Goal: A working ERPNext where we can create an Item, see it in the list and export it.

- path: `self-host-erpnext/`
- keys: none
- tools: bash, docker, git
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via frappe-docker · reliability 7/7

### self-host-odoo-community 1.0.0

Self-host Odoo Community 19 with Postgres behind localhost (LGPL-3.0)

Goal: A working Odoo Community where we can create a product, see it in the list and export it.

- path: `self-host-odoo-community/`
- keys: ODOO_PG_PASSWORD
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 3/3 via self-host-docker · reliability 7/7

### track-inventory-and-reorder 1.0.0

Track stock with moves (in/out), show on-hand per SKU and list SKUs at or below their reorder point

Goal: On-hand stock is always the sum of recorded moves, and the reorder report says what to buy.

- path: `track-inventory-and-reorder/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via stdlib-sqlite · reliability 8/8
<!-- lp:generated:end -->
