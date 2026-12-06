# track-inventory-and-reorder

Track stock with moves (in/out), show on-hand per SKU and list SKUs at or below their reorder point

## Goal
On-hand stock is always the sum of recorded moves, and the reorder report says what to buy.

## Steps
1. Create items with reorder points (`item SKU NAME --reorder N`).
2. Every in/out is a move (PO receipt +, delivery -); never edit on-hand directly.
3. `stock` for on-hand, `reorder` for the buy list, `export-csv moves` for audit.

## Edge cases
- Returns: a positive move with ref RET<n>.
- Stocktake differences: an adjustment move with a reason.

## Don'ts
- Don't allow negative stock (sales orders check on-hand first).
