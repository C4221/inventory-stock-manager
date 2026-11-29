# Test record

All manual tests start from a fresh run: `python inventory.py`, then choose
**7 (Load)** so the 10 products in `sample_data.json` are in memory, unless the
test says otherwise. Fill in **Actual** and **Pass?** after running each test on
the final `main` branch.

Automatic tests: `python -m unittest -v`.

| # | Feature | Student | Input | Expected | Actual | Pass? |
|---|---|---|---|---|---|---|
| 1 | Sell an order (two valid lines) | Karim | 7, 3, `P001` `5`, `P002` `2`, blank ID | Order accepted, total $48.48. P001 falls to 35. | Order accepted. Total: $48.48 | Pass |
| 2 | Sell an order (exact limit: all remaining) | Karim | 7, 3, `P010` `2`, blank ID, 5 | Order accepted, $178.00, 0 left. P010 is below its minimum in the report. | Order accepted. Total: $178.00 | Pass |
| 3 | Sell an order (one line too big) | Karim | 7, 3, `P001` `5`, `P002` `99`, blank ID | Order rejected: only 15 in stock. No stock changed. | Order rejected: Wireless Mouse: only 15 in stock | Pass |
| 4 | Sell an order (unknown ID, then empty) | Karim | 7, 3, `P999`, blank ID | "No product with ID 'P999'." then "The order was empty." | Product ID: No product with ID 'P999'. | Pass |
| 5 | Save then Load | Karim | 7, 3 `P002` `5`, blank, 6, 8. Run again, 7, 4, `P002` | P002 shows quantity 10 after the reload. | P002   Wireless Mouse           Electronics  $   12.99    10 | Pass |
| 6 | Load (missing file) | Karim | Rename `sample_data.json`, run, 1 add a product, then 7 | File-not-found message, the added product is still there. | uld not load: file not found: sample_data.json | Pass |
| 7 | Add product with a minimum level | Mohamad | 7, 1, `P011`, `Sticky Notes`, `Stationery`, `1.75`, `30`, `12` | Product added. Find `P011` shows it. | Product ID: Name: Category: Price: Quantity: Minimum stock level (0 for .. | Pass |
| 8 | Add product (duplicate ID) | Mohamad | 7, 1, `P001` | Rejected: ID already exists. P001 unchanged. | Product ID: ID 'P001' is already used. | Pass |
| 9 | Add product (invalid price) | Mohamad | 7, 1, `P012`, `Tape`, `Stationery`, `-3` | Rejected with a message. Find `P012` finds nothing. | Product ID: Name: Category: Price: Price must be a number of 0 or more. | Pass |
| 10 | Edit product (blank keeps the value) | Mohamad | 7, 2, `P001`, blanks, `6.00`, blanks, 4, `P001` | Price becomes 6.00, name and quantity unchanged. | Name [USB-C Cable]: Category [Electronics]: Price [4.5]: Quantity [40]: .. | Pass |
| 11 | Find product (no match) | Mohamad | 7, 4, `laptop` | "No product matches 'laptop'." | Product ID or part of a name: No product matches 'laptop'. | Pass |
| 12 | Summary report (no records, then with data) | Mohamad | 5 on a fresh start; then 7, 3 `P001` `5`, blank, 5 | 0 products and $0.00 when empty. With data: total, below-minimum list with units needed, top seller P001. | Top sellers (5 sold): P001 | Pass |

Notes:
- Tests 2 and 3 are the boundary pair: selling the last of the stock is fine,
  selling one more than there is rejects the whole order.
- Test 6 moves `sample_data.json`, so put the name back afterwards.
- Test 12 runs the report before anything is in memory, to check it does not
  divide by nothing.
