# Test record

All manual tests start from a fresh run: `python inventory.py`, then choose
**6 (Load)** so the 10 products in `sample_data.json` are in memory, unless the
test says otherwise. Fill in **Actual** and **Pass?** after running each test on
the final `main` branch.

Automatic tests: `python -m unittest -v`.

| # | Feature | Student | Input | Expected | Actual | Pass? |
|---|---|---|---|---|---|---|
| 1 | Sell stock (valid) | Karim | 2, `P001`, `5` | "Sold 5 x USB-C Cable for $22.50. 35 left in stock." | Product ID: Quantity to sell (in stock: 40): Sold 5 x USB-C Cable for $22... | Pass |
| 2 | Sell stock (more than stock) | Karim | 2, `P003`, `10` | "Sale rejected: only 3 in stock". P003 still has 3. | Product ID: Quantity to sell (in stock: 3): Sale rejected: only 3 in stock | Pass |
| 3 | Sell stock (exact limit: all remaining) | Karim | 2, `P010`, `2`, then 4 | Sale of $178.00, 0 left. Report lists P010 as low stock. | Product ID: Quantity to sell (in stock: 2): Sold 2 x Office Chair for $178.. | Pass |
| 4 | Menu (invalid choice) | Karim | `9`, then `abc` | "Invalid choice. Please enter a number from 1 to 7." twice, menu shown again. | Invalid choice. Please enter a number from 1 to 7. | Pass |
| 5 | Save then Load | Karim | 2 `P002` `5`, then 5, then 7. Run again, 6, 3 `P002` | P002 shows quantity 10 after reload. | P002   Wireless Mouse           Electronics  $   12.99    10 | Pass |
| 6 | Load (missing file) | Karim | Rename `sample_data.json`, run, 1 add a product, then 6 | File-not-found message, the added product is still there. | uld not load: file not found: sample_data.json | Pass |
| 7 | Add product (valid) | Mohamad | 1, `P011`, `Sticky Notes`, `Stationery`, `1.75`, `30` | Product added. Find `P011` shows it. | Product ID: Name: Category: Price: Quantity: Added Sticky Notes (P011). | Pass |
| 8 | Add product (duplicate ID) | Mohamad | 1, `P001`, ... | Rejected: ID already exists. P001 unchanged. | Product ID: ID 'P001' is already used. | Pass |
| 9 | Add product (invalid price) | Mohamad | 1, `P012`, `Tape`, `Stationery`, `-3` (and `abc`) | Rejected with a message. No P012 added. | Product ID: Name: Category: Price: Price must be a number of 0 or more. | Pass |
| 10 | Find product (no match) | Mohamad | 3, `laptop` | "No product matches 'laptop'." | Product ID or part of a name: No product matches 'laptop'. | Pass |
| 11 | Summary report (no records) | Mohamad | Fresh start, **do not load**, choose 4 | 0 products, total value $0.00, no crash. | Products stored  : 0 | Pass |
| 12 | Summary report (with data) | Mohamad | 4 | 10 products, total $1052.35, categories, low stock P003 P005 P006 P009 P010. | Total stock value: $1052.35 | Pass |

Notes:
- Test 3 is the exact boundary: selling exactly the quantity in stock must work
  and leave 0, while selling one more (test 2) must be rejected.
- Test 12 total, worked out by hand: 180 + 194.85 + 26.25 + 135 + 0 + 30 + 165
  + 47.25 + 96 + 178 = 1052.35.
- Test 6: rename the file back to `sample_data.json` afterwards.
