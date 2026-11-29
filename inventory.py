"""
Inventory and Stock Manager
CSC/BIF243 Python Project - Fall 2026

Karim Abou Issa    - Product fields and stock value, saved-record conversion, input readers
Mohamad Khanafer   - Add product, Edit product, Find product, Summary report, restock list
Ali Mohamad Dirani - Product.sell, sell a whole order, top sellers, Save and Load, menu loop

Run it with:  python inventory.py
"""

import json
import os

DATA_FILE = "sample_data.json"


# ---------------------------------------------------------------------------
# Product
# ---------------------------------------------------------------------------

# Owner: Karim Abou Issa
class Product:
    def __init__(self, pid, name, category, price, quantity, min_stock=0, units_sold=0):
        self.id = pid
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity
        self.min_stock = min_stock
        self.units_sold = units_sold

    # Owner: Mohamad Khanafer  (issue #19)
    def is_low(self):
        """True if we are below this product's own minimum."""
        return self.quantity < self.min_stock

    # Owner: Mohamad Khanafer
    def units_needed(self):
        """How many units are missing to get back to the minimum."""
        return max(0, self.min_stock - self.quantity)

    # Owner: Ali Mohamad Dirani (issue #2)
    def sell(self, qty):
        """Sell qty units and return what they were worth.

        Both checks run first, so a rejected sale changes nothing.
        """
        if qty <= 0:
            raise ValueError("quantity must be more than 0")
        if qty > self.quantity:
            raise ValueError(f"only {self.quantity} in stock")

        self.quantity = self.quantity - qty
        self.units_sold = self.units_sold + qty
        return self.price * qty

    # Owner: Karim Abou Issa
    def stock_value(self):
        """What the units still on the shelf are worth."""
        return self.price * self.quantity

    # Shared - used by save_data
    # Owner: Karim Abou Issa
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "quantity": self.quantity,
            "min_stock": self.min_stock,
            "units_sold": self.units_sold,
        }

    # Shared - used by load_data
    @classmethod
    # Owner: Karim Abou Issa
    def from_dict(cls, data):
        """Build a Product from one saved record.

        KeyError if a field is missing, ValueError if a value is wrong, so
        load_data can throw the file back instead of crashing.
        """
        pid = str(data["id"]).strip()
        name = str(data["name"]).strip()
        category = str(data["category"]).strip()
        price = float(data["price"])
        quantity = int(data["quantity"])
        min_stock = int(data.get("min_stock", 0))
        units_sold = int(data.get("units_sold", 0))

        if pid == "" or name == "":
            raise ValueError("a product is missing its ID or name")
        if price < 0 or quantity < 0 or min_stock < 0 or units_sold < 0:
            raise ValueError("product " + pid + " has a negative price, quantity, minimum or sales")

        return cls(pid, name, category, price, quantity, min_stock, units_sold)


# ---------------------------------------------------------------------------
# Inventory
# ---------------------------------------------------------------------------

class Inventory:
    def __init__(self):
        # key = product ID, value = Product object
        self.products = {}

    # Shared
    # Owner: Karim Abou Issa
    def find_by_id(self, pid):
        """Return the Product with this exact ID, or None."""
        return self.products.get(pid.strip())

    # Owner: Mohamad Khanafer  (issue #1)
    def add_product(self, product):
        """Add it unless the ID is taken. True if added, False if not."""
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

    # Owner: Mohamad Khanafer  (issue #20)
    def edit_product(self, pid, name=None, category=None, price=None, quantity=None,
                     min_stock=None):
        """Change only the fields that are given. Return False for an unknown ID."""
        product = self.find_by_id(pid)
        if product is None:
            return False
        if name is not None:
            product.name = name
        if category is not None:
            product.category = category
        if price is not None:
            product.price = price
        if quantity is not None:
            product.quantity = quantity
        if min_stock is not None:
            product.min_stock = min_stock
        return True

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

    # Owner: Mohamad Khanafer  (issue #19)
    def restock_list(self):
        """Every product below its own minimum, as [(product, units_needed)]."""
        low = [product for product in self.products.values() if product.is_low()]
        return [(product, product.units_needed())
                for product in sorted(low, key=lambda product: product.id)]

    # Owner: Ali Mohamad Dirani (issue #21)
    def sell_order(self, lines):
        """Sell several (id, quantity) lines as one order.

        Repeated lines for the same product are added up first, and every
        line is checked before anything comes off the shelf, so a rejected
        order leaves the inventory alone. (True, total) on success, or
        (False, message) if a line cannot be done.
        """
        wanted, order = {}, []
        for pid, qty in lines:
            product = self.find_by_id(pid)
            if product is None:
                return False, f"no product with ID '{pid}'"
            if qty <= 0:
                return False, f"{product.name}: quantity must be more than 0"
            if pid not in wanted:
                order.append(pid)
                wanted[pid] = 0
            wanted[pid] += qty

        for pid in order:
            product = self.products[pid]
            if wanted[pid] > product.quantity:
                return False, f"{product.name}: only {product.quantity} in stock"

        total = 0.0
        for pid in order:
            total += self.products[pid].sell(wanted[pid])
        return True, total

    # Owner: Ali Mohamad Dirani (issue #22)
    def top_sellers(self):
        """Every product tied for the highest number of units sold."""
        if not self.products:
            return []
        best = max(product.units_sold for product in self.products.values())
        if best == 0:
            return []
        tied = [product for product in self.products.values() if product.units_sold == best]
        return sorted(tied, key=lambda product: product.id)


# ---------------------------------------------------------------------------
# Save and Load
# ---------------------------------------------------------------------------

# Owner: Ali Mohamad Dirani (issue #5)
def save_data(inventory, path):
    """Write every product to a JSON file. Return how many were saved."""
    records = [product.to_dict() for product in inventory.products.values()]
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(records, handle, indent=2)
        handle.write("\n")
    return len(records)


# Owner: Ali Mohamad Dirani (issue #5)
def load_data(path):
    """Read the JSON file and rebuild the products.

    Return (inventory, error), and never crash: a missing or broken file
    comes back as (None, "message").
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


# Owner: Ali Mohamad Dirani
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
# Owner: Karim Abou Issa
def product_line(product):
    return (f"{product.id:<6} {product.name:<24} {product.category:<12} "
            f"${product.price:>8.2f} {product.quantity:>5}")


# Shared - print a list of products with a header
# Owner: Karim Abou Issa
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

    min_stock = read_int("Minimum stock level (0 for none): ")
    if min_stock is None or min_stock < 0:
        print("The minimum level must be a whole number of 0 or more.")
        return

    inventory.add_product(Product(pid, name, category, price, quantity, min_stock))
    print(f"Added {name} ({pid}).")


# Owner: Mohamad Khanafer  (issue #20)
def read_float_or_keep(prompt, current):
    """An empty answer keeps the current value. Return None if the answer is bad."""
    text = read_text(prompt)
    if text == "":
        return current
    try:
        value = float(text)
    except ValueError:
        return None
    # float() also accepts "nan" and "inf", which are no use as a price
    if value != value or value in (float("inf"), float("-inf")):
        return None
    return value if value >= 0 else None


# Owner: Mohamad Khanafer  (issue #20)
def read_int_or_keep(prompt, current):
    """An empty answer keeps the current value. Return None if the answer is bad."""
    text = read_text(prompt)
    if text == "":
        return current
    try:
        value = int(text)
    except ValueError:
        return None
    return value if value >= 0 else None


# Owner: Mohamad Khanafer  (issue #20)
def handle_edit(inventory):
    pid = read_text("Product ID: ")
    product = inventory.find_by_id(pid)
    if product is None:
        print(f"No product with ID '{pid}'.")
        return

    print_products([product])
    print("Press Enter on its own to keep the value in brackets.")

    name = read_text(f"Name [{product.name}]: ") or product.name
    category = read_text(f"Category [{product.category}]: ") or product.category
    price = read_float_or_keep(f"Price [{product.price}]: ", product.price)
    quantity = read_int_or_keep(f"Quantity [{product.quantity}]: ", product.quantity)
    min_stock = read_int_or_keep(f"Minimum stock [{product.min_stock}]: ", product.min_stock)

    if price is None or quantity is None or min_stock is None:
        print("Numbers must be valid and 0 or more. Nothing was changed.")
        return

    inventory.edit_product(pid, name, category, price, quantity, min_stock)
    print(f"Updated {name} ({pid}).")


# Owner: Ali Mohamad Dirani (issue #21)
def handle_sell(inventory):
    """Menu option 3. Reads order lines until the ID is left blank."""
    print("Type a product ID and a quantity. Leave the ID blank to finish the order.")

    lines = []
    while True:
        pid = read_text("Product ID: ")
        if pid == "":
            break
        product = inventory.find_by_id(pid)
        if product is None:
            print(f"No product with ID '{pid}'.")
            continue
        qty = read_int(f"Quantity (in stock: {product.quantity}): ")
        if qty is None:
            print("Quantity must be a whole number.")
            continue
        lines.append((pid, qty))

    if not lines:
        print("The order was empty.")
        return

    print("\nOrder")
    for pid, qty in lines:
        print(f"  {qty} x {inventory.find_by_id(pid).name} ({pid})")

    accepted, result = inventory.sell_order(lines)
    if not accepted:
        print("Order rejected:", result)
        print("No stock was changed.")
        return
    print(f"Order accepted. Total: ${result:.2f}")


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

    restock = inventory.restock_list()
    print(f"\nBelow the minimum level: {len(restock)}")
    for product, needed in restock:
        print(f"  {product_line(product)}  -> need {needed} more")

    sold = [(product, product.units_sold)
            for product in sorted(inventory.products.values(), key=lambda p: p.id)
            if product.units_sold > 0]
    print(f"\nProducts with sales: {len(sold)}")
    for product, count in sold:
        print(f"  {product.id:<6} {product.name:<24} {count:>4} sold")

    top = inventory.top_sellers()
    if top:
        print(f"\nTop sellers ({top[0].units_sold} sold): " + ", ".join(p.id for p in top))
    else:
        print("\nTop sellers: nothing sold yet")


# Owner: Ali Mohamad Dirani (issue #5)
def handle_save(inventory):
    if not inventory.products:
        print("There is nothing to save yet.")
        return
    count = save_data(inventory, DATA_FILE)
    print(f"Saved {count} product(s) to {DATA_FILE}.")


# Owner: Ali Mohamad Dirani (issue #5)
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
2. Edit product
3. Sell an order
4. Find product
5. Summary report
6. Save
7. Load
8. Exit"""


# Owner: Ali Mohamad Dirani
def main():
    inventory = Inventory()

    while True:
        print(MENU)
        try:
            choice = input("Choose 1-8: ").strip()

            if choice == "1":
                handle_add(inventory)
            elif choice == "2":
                handle_edit(inventory)
            elif choice == "3":
                handle_sell(inventory)
            elif choice == "4":
                handle_find(inventory)
            elif choice == "5":
                handle_report(inventory)
            elif choice == "6":
                handle_save(inventory)
            elif choice == "7":
                inventory = handle_load(inventory)
            elif choice == "8":
                print("Goodbye.")
                break
            else:
                print("Invalid choice. Please enter a number from 1 to 8.")

        except (EOFError, KeyboardInterrupt):
            # Ctrl+C / Ctrl+Z or the end of a piped input file
            print("\nGoodbye.")
            break


if __name__ == "__main__":
    main()
