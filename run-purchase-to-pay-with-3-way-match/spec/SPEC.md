# run-purchase-to-pay-with-3-way-match

Run purchase-to-pay: raise a PO, receive goods, and hold supplier bills that don't match PO price or received quantity

## Goal
We only pay for what we ordered and received, at the agreed price.

## Steps
1. `po SUPPLIER SKU:QTY:PRICE...`
2. `receive PO SKU:QTY...` (over-receipt refused).
3. `bill PO SKU:QTY:PRICE...` -> exceptions list; PO status 'hold' until resolved, else 'billed'.

## Edge cases
- Partial deliveries: bill only what was received.
- Price tolerance: set tol_pct for small rounding differences.

## Don'ts
- Don't pay bills on hold.
