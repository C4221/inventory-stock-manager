# Inventory and Stock Manager

CSC/BIF243 Python Project, Fall 2026.

A console program for a small shop: it keeps a list of products, lets you add
new ones, sell stock, search, print a summary report, and save/load everything
to a JSON file. Python 3, standard library only.

## Team

| Name | Role |
|---|---|
| Karim Abou Issa | Repository owner, `Product` class, Sell stock, menu, input checks |
| Mohamad Khanafer | Add product, Find product |
| Ali Dirani | Summary report, Save and Load |

## How to run

You need Python 3.8 or newer. No packages to install.

```
git clone https://github.com/<owner>/inventory-stock-manager.git
cd inventory-stock-manager
python inventory.py
```

On Windows you can also use `py inventory.py`.

## Menu

```
==== INVENTORY MANAGER ====
1. Add product
2. Sell stock
3. Find product
4. Summary report
5. Save
6. Load
7. Exit
```

| Choice | What it does |
|---|---|
| 1 Add product | Asks for ID, name, category, price and quantity. Rejects a duplicate ID, text where a number is expected, and negative numbers. |
| 2 Sell stock | Asks for an ID and a quantity. Rejects an unknown ID, 0 or negative, and more than what is in stock. Prints the sale value. |
| 3 Find product | Type an exact ID or part of a name (not case-sensitive). Prints every match, or a "no match" message. |
| 4 Summary report | Number of products, total stock value, value per category, and products at or below the low-stock limit (5). |
| 5 Save | Writes all products to `sample_data.json`. |
| 6 Load | Reads `sample_data.json` and rebuilds the products. If the file is missing or broken it prints a message and keeps what is already in memory. |
| 7 Exit | Quits the program. |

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
tests.md              manual test table (12 tests, 4 per student)
docs/design.md        pseudocode and flowcharts, one per student
AI_USE.md             how each of us used AI tools
```

## Classes and functions

| Name | Owner | What it does |
|---|---|---|
| `Product.__init__` | Karim | Stores id, name, category, price, quantity |
| `Product.sell(qty)` | Karim | Checks the quantity and the stock, reduces stock, returns the sale value |
| `Product.stock_value()` | Karim | `price * quantity` |
| `Product.to_dict()` / `from_dict()` | Shared (Karim) | Convert to and from a saved record, with checks on the values |
| `read_int`, `read_float`, `read_text` | Karim | Read input without crashing on bad values |
| `main()` | Karim | Menu loop |
| `Inventory.add_product` | Mohamad | Adds a product unless the ID already exists |
| `Inventory.find_by_name` | Mohamad | Case-insensitive search on part of the name |
| `Inventory.remove_product` | Mohamad | Removes a product by ID |
| `Inventory.total_value` | Ali | Total stock value of all products |
| `Inventory.value_by_category` | Ali | Stock value grouped by category |
| `Inventory.low_stock(limit)` | Ali | Products with quantity at or below the limit |
| `save_data`, `load_data` | Ali | JSON file save and load, safe on missing/corrupt files |
| `Inventory.find_by_id`, `product_line`, `print_products` | Shared | Small helpers used by everyone |

## How we worked

- One GitHub issue per feature (Add, Sell, Find, Report, Save/Load), one for
  testing and one for setup. Each issue names the owner and how to check it.
- Progress is tracked on the project board (To do / In progress / Done).
- Each of us worked on our own branch and opened a pull request. Another team
  member reviewed it before it was merged into `main`.
- Commit history: every commit is made from the author's own GitHub account,
  so `git log` and the Contributors page show who wrote what.

## Final version

Final commit submitted: `<fill in before submission>`
