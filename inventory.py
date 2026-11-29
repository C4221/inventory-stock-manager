"""
Inventory and Stock Manager
CSC/BIF243 Python Project - Fall 2026

Team:
    Karim Abou Issa    - Product class, Sell stock, menu loop, input checks, Save and Load
    Mohamad Khanafer   - Add product, Find product, Summary report

Run with:  python inventory.py
"""

import json
import os

DATA_FILE = "sample_data.json"
LOW_STOCK_LIMIT = 5


# ---------------------------------------------------------------------------
# Product
# ---------------------------------------------------------------------------

# Owner: Karim Abou Issa
class Product:
    def __init__(self, pid, name, category, price, quantity):
        self.id = pid
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    # Owner: Karim Abou Issa  (issue #2)
    def sell(self, qty):
        """Sell qty units and return the sale value (price * qty).

        Both checks run before anything changes, so a rejected sale
        leaves the product exactly as it was.
        """
        if qty <= 0:
            raise ValueError("quantity must be more than 0")
        if qty > self.quantity:
            raise ValueError(f"only {self.quantity} in stock")

        self.quantity = self.quantity - qty
        return self.price * qty

    # Owner: Karim Abou Issa
    def stock_value(self):
        """Value of the units we still have: price * quantity."""
        return self.price * self.quantity

    # Shared (written by Karim, used by save_data)
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "quantity": self.quantity,
        }

    # Shared (written by Karim, used by load_data)
    @classmethod
    def from_dict(cls, data):
        """Build a Product from one saved record.

        Raises KeyError if a field is missing and ValueError if a value is
        wrong, so load_data can reject a broken file instead of crashing.
        """
        pid = str(data["id"]).strip()
        name = str(data["name"]).strip()
        category = str(data["category"]).strip()
        price = float(data["price"])
        quantity = int(data["quantity"])

        if pid == "" or name == "":
            raise ValueError("a product is missing its ID or name")
        if price < 0 or quantity < 0:
            raise ValueError("product " + pid + " has a negative price or quantity")

        return cls(pid, name, category, price, quantity)


# ---------------------------------------------------------------------------
# Inventory
# ---------------------------------------------------------------------------

class Inventory:
    def __init__(self):
        # key = product ID, value = Product object
        self.products = {}

    # Shared
    def find_by_id(self, pid):
        """Return the Product with this exact ID, or None."""
        return self.products.get(pid.strip())

    # Owner: Mohamad Khanafer  (issue #1)
    def add_product(self, product):
        """Add the product if its ID is not used yet.
        Return True if it was added, False if the ID already exists."""
        if product.id in self.products:
            return False
        self.products[product.id] = product
        return True

    # Owner: Mohamad Khanafer  (issue #3)
    def find_by_name(self, text):
        """Return a list of products whose name contains text (ignore case)."""
        needle = text.strip().lower()
        if needle == "":
            return []
        matches = [p for p in self.products.values() if needle in p.name.lower()]
        return sorted(matches, key=lambda p: p.id)

    # Owner: Mohamad Khanafer
    def remove_product(self, pid):
        """Remove the product with this ID. Return it, or None if not found."""
        return self.products.pop(pid.strip(), None)

    # Owner: Mohamad Khanafer  (issue #4)
    def total_value(self):
        """Return the stock value of all products added together."""
        return sum(product.stock_value() for product in self.products.values())

    # Owner: Mohamad Khanafer  (issue #4)
    def value_by_category(self):
        """Return a dict {category: total stock value of that category}."""
        totals = {}
        for product in self.products.values():
            totals[product.category] = totals.get(product.category, 0) + product.stock_value()
        return totals

    # Owner: Mohamad Khanafer  (issue #4)
    def low_stock(self, limit):
        """Return a list of products with quantity <= limit."""
        return sorted((product for product in self.products.values()
                       if product.quantity <= limit), key=lambda product: product.id)


# ---------------------------------------------------------------------------
# Save and Load
# ---------------------------------------------------------------------------

# Owner: Karim Abou Issa  (issue #5)
def save_data(inventory, path):
    """Write every product to a JSON file. Return how many were saved."""
    records = [product.to_dict() for product in inventory.products.values()]
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(records, handle, indent=2)
        handle.write("\n")
    return len(records)


# Owner: Karim Abou Issa  (issue #5)
def load_data(path):
    """Read the JSON file and rebuild the products.

    Return (inventory, error). On success error is None. If the file is
    missing or broken, return (None, "message") - never crash.
    """
    if not os.path.exists(path):
        return None, f"file not found: {path}"

    try:
        with open(path, encoding="utf-8") as handle:
            records = json.load(handle)
    except json.JSONDecodeError as error:
        return None, f"'{path}' is not valid JSON ({error})"
    except OSError as error:
        return None, f"could not read '{path}' ({error})"

    if not isinstance(records, list):
        return None, f"'{path}' should hold a list of products"

    inventory = Inventory()
    for record in records:
        try:
            product = Product.from_dict(record)
        except (KeyError, TypeError, ValueError) as error:
            return None, f"bad record in '{path}': {error}"
        if not inventory.add_product(product):
            return None, f"duplicate ID {product.id} in '{path}'"

    return inventory, None


# ---------------------------------------------------------------------------
# Input helpers - they never crash on bad input, they return None instead
# ---------------------------------------------------------------------------

# Owner: Karim Abou Issa
def read_text(prompt):
    return input(prompt).strip()


# Owner: Karim Abou Issa
def read_int(prompt):
    """Ask for a whole number. Return it, or None if the input is not one."""
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        return None


# Owner: Karim Abou Issa
def read_float(prompt):
    """Ask for a number like 4.5. Return it, or None if the input is not one."""
    text = input(prompt).strip()
    try:
        value = float(text)
    except ValueError:
        return None
    # float() also accepts "nan" and "inf", which make no sense as a price
    if value != value or value in (float("inf"), float("-inf")):
        return None
    return value


# Shared - one line of the product table
def product_line(product):
    return (f"{product.id:<6} {product.name:<24} {product.category:<12} "
            f"${product.price:>8.2f} {product.quantity:>5}")


# Shared - print a list of products with a header
def print_products(products):
    print(f"{'ID':<6} {'Name':<24} {'Category':<12} {'Price':>9} {'Qty':>5}")
    print("-" * 60)
    for product in products:
        print(product_line(product))


# ---------------------------------------------------------------------------
# Menu actions - these read input and print; the work is done above
# ---------------------------------------------------------------------------

# Owner: Mohamad Khanafer  (issue #1)
def handle_add(inventory):
    pid = read_text("Product ID: ")
    if pid == "":
        print("The ID cannot be empty.")
        return
    if inventory.find_by_id(pid) is not None:
        print(f"ID '{pid}' is already used.")
        return

    name = read_text("Name: ")
    if name == "":
        print("The name cannot be empty.")
        return

    category = read_text("Category: ")
    price = read_float("Price: ")
    if price is None or price < 0:
        print("Price must be a number of 0 or more.")
        return

    quantity = read_int("Quantity: ")
    if quantity is None or quantity < 0:
        print("Quantity must be a whole number of 0 or more.")
        return

    inventory.add_product(Product(pid, name, category, price, quantity))
    print(f"Added {name} ({pid}).")


# Owner: Karim Abou Issa  (issue #2)
def handle_sell(inventory):
    pid = read_text("Product ID: ")
    product = inventory.find_by_id(pid)
    if product is None:
        print(f"No product with ID '{pid}'.")
        return

    qty = read_int(f"Quantity to sell (in stock: {product.quantity}): ")
    if qty is None:
        print("Quantity must be a whole number.")
        return

    try:
        sale_value = product.sell(qty)
    except ValueError as error:
        print("Sale rejected:", error)
        return

    print(f"Sold {qty} x {product.name} for ${sale_value:.2f}. "
          f"{product.quantity} left in stock.")


# Owner: Mohamad Khanafer  (issue #3)
def handle_find(inventory):
    text = read_text("Product ID or part of a name: ")
    if text == "":
        print("Nothing to search for.")
        return

    exact = inventory.find_by_id(text)
    if exact is not None:
        print_products([exact])
        return

    matches = inventory.find_by_name(text)
    if not matches:
        print(f"No product matches '{text}'.")
        return
    print_products(matches)


# Owner: Mohamad Khanafer  (issue #4)
def handle_report(inventory):
    print(f"Products stored  : {len(inventory.products)}")
    print(f"Total stock value: ${inventory.total_value():.2f}")

    if inventory.products:
        print("\nValue per category")
        for category, value in sorted(inventory.value_by_category().items()):
            print(f"  {category:<14} ${value:.2f}")

    low = inventory.low_stock(LOW_STOCK_LIMIT)
    print(f"\nLow stock (quantity <= {LOW_STOCK_LIMIT}): {len(low)}")
    for product in low:
        print("  " + product_line(product))


# Owner: Karim Abou Issa  (issue #5)
def handle_save(inventory):
    if not inventory.products:
        print("There is nothing to save yet.")
        return
    count = save_data(inventory, DATA_FILE)
    print(f"Saved {count} product(s) to {DATA_FILE}.")


# Owner: Karim Abou Issa  (issue #5)
def handle_load(inventory):
    """Return the inventory to use from now on (the old one if loading fails)."""
    loaded, error = load_data(DATA_FILE)
    if loaded is None:
        print(f"Could not load: {error}")
        print("Keeping the products already in memory.")
        return inventory
    print(f"Loaded {len(loaded.products)} product(s) from {DATA_FILE}.")
    return loaded


# ---------------------------------------------------------------------------
# Main menu
# ---------------------------------------------------------------------------

MENU = """
==== INVENTORY MANAGER ====
1. Add product
2. Sell stock
3. Find product
4. Summary report
5. Save
6. Load
7. Exit"""


# Owner: Karim Abou Issa
def main():
    inventory = Inventory()

    while True:
        print(MENU)
        try:
            choice = input("Choose 1-7: ").strip()

            if choice == "1":
                handle_add(inventory)
            elif choice == "2":
                handle_sell(inventory)
            elif choice == "3":
                handle_find(inventory)
            elif choice == "4":
                handle_report(inventory)
            elif choice == "5":
                handle_save(inventory)
            elif choice == "6":
                inventory = handle_load(inventory)
            elif choice == "7":
                print("Goodbye.")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 7.")

        except (EOFError, KeyboardInterrupt):
            # Ctrl+C / Ctrl+Z or the end of a piped input file
            print("\nGoodbye.")
            break


if __name__ == "__main__":
    main()
