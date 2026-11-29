# Inventory and Stock Manager

CSC/BIF243 Python Project, Fall 2026.

A console program for a small shop. Every product carries its own minimum
stock level, so the report can tell you what to reorder. You can add and edit
products, search by name or ID, sell a whole order in one go, print a summary,
and save or load the lot to a JSON file. Plain Python 3, standard library
only, nothing to install.

## Team

| Name | Role |
|---|---|
| Karim Abou Issa | Repository owner, `Product` fields and stock value, saved-record conversion, input readers, test plan |
| Mohamad Khanafer | Add product, Edit product, Find product, Summary report, minimum stock level, restock list |
| Ali Mohamad Dirani | `Product.sell`, sell a whole order, `top_sellers`, Save and Load, the menu loop, `read_float` |

## How to run

You need Python 3.8 or newer. No packages to install.

```
git clone https://github.com/C4221/inventory-stock-manager.git
cd inventory-stock-manager
python inventory.py
```

On Windows you can also use `py inventory.py`.

## Menu

```
==== INVENTORY MANAGER ====
1. Add product
2. Edit product
3. Sell an order
4. Find product
5. Summary report
6. Save
7. Load
8. Exit
```

| Choice | What it does |
|---|---|
| 1 Add product | Asks for ID, name, category, price, quantity and minimum stock level. Rejects a duplicate ID, text where a number is expected, and negative numbers. |
| 2 Edit product | Shows the product and asks for each value in turn; an empty answer keeps the current one. A bad number changes nothing. |
| 3 Sell an order | Type a product ID and a quantity, once per line, and leave the ID blank to finish. Every line is checked first: if one is impossible the whole order is rejected and no stock changes. Otherwise it prints the total. |
| 4 Find product | Type an exact ID or part of a name (not case-sensitive). Prints every match, or a "no match" message. |
| 5 Summary report | Products stored, total stock value, value per category, everything below its own minimum stock level with the units needed, units sold per product, and every product tied for the most sales. |
| 6 Save | Writes all products to `sample_data.json`. |
| 7 Load | Reads `sample_data.json` and rebuilds the products. If the file is missing or broken it prints a message and keeps what is already in memory. |
| 8 Exit | Quits the program. |

Any rejected input prints a message and leaves every record unchanged.

## How to test

Unit tests (automatic):

```
python -m unittest -v
```

Manual tests: follow the steps in [tests.md](tests.md). Each test lists the
exact input to type and the result we expect.

## Project structure

```
inventory.py          the whole program (classes, file functions, menu)
sample_data.json      10 sample products in 4 categories, one out of stock
test_inventory.py     unit tests
tests.md              manual test record (12 tests, four run by each of us)
docs/design.md        pseudocode and flowcharts, one per student
AI_USE.md             AI use, and who did what
```

## Classes and functions

| Name | Owner | What it does |
|---|---|---|
| `Product.__init__` | Karim | Stores id, name, category, price, quantity, minimum level and units sold |
| `Product.sell(qty)` | Ali | Checks the quantity and the stock, reduces stock and counts the sale |
| `Product.stock_value()` | Karim | `price * quantity` |
| `Product.is_low()` / `units_needed()` | Mohamad | Below its own minimum, and how many units are missing |
| `Product.to_dict()` / `from_dict()` | Karim | Convert to and from a saved record, with checks on the values |
| `read_int`, `read_text` | Karim | Read input without crashing on bad values |
| `read_float` (refuses nan and inf) | Ali | The same, but numbers that are not normal |
| `main()` | Ali | Menu loop |
| `Inventory.sell_order(lines)` | Ali | Checks every line, then sells the whole order or nothing at all |
| `Inventory.top_sellers()` | Ali | Every product tied for the highest number of units sold |
| `save_data`, `load_data` | Ali | JSON save and load, safe on missing or corrupt files |
| `handle_save`, `handle_load` | Ali | Menu options 6 and 7 |
| `Inventory.add_product` | Mohamad | Adds a product unless the ID already exists |
| `Inventory.edit_product` | Mohamad | Changes only the fields it is given |
| `Inventory.restock_list` | Mohamad | Everything below its own minimum, with the units needed |
| `Inventory.find_by_name` | Mohamad | Case-insensitive search on part of the name |
| `Inventory.total_value` / `value_by_category` | Mohamad | Stock value, overall and per category |
| `handle_add`, `handle_edit`, `handle_find`, `handle_report` | Mohamad | Menu options 1, 2, 4 and 5 |
| `Inventory.find_by_id`, `product_line`, `print_products` | Karim | Small helpers used across the program |

## How we worked

- One GitHub issue per feature, plus one for testing and one for the setup.
  Each issue names who owns it and how to check it.
- Progress sat on the project board (To do / In progress / Done).
- Each of us worked on our own branch and opened a pull request, and the other
  one read it before it went into `main`.
- Each of us commits from our own GitHub account, so `git log` and the
  Contributors page show who wrote what.

## Known issues

- `Inventory.remove_product` works and has a test, but no menu option calls it
  yet.

The edit screen used to accept `inf` as a price while the add screen rejected
it. Both readers check for it now, and the edit path has a test.

## Final version

Final commit submitted: the last commit on `main`.
