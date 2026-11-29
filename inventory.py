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
        raise NotImplementedError("add_product - Mohamad, issue #1")

    # Owner: Mohamad Khanafer  (issue #3)
    def find_by_name(self, text):
        """Return a list of products whose name contains text (ignore case)."""
        raise NotImplementedError("find_by_name - Mohamad, issue #3")

    # Owner: Mohamad Khanafer
    def remove_product(self, pid):
        """Remove the product with this ID. Return it, or None if not found."""
        raise NotImplementedError("remove_product - Mohamad")

    # Owner: Mohamad Khanafer  (issue #4)
    def total_value(self):
        """Return the stock value of all products added together."""
        raise NotImplementedError("total_value - Ali, issue #4")

    # Owner: Mohamad Khanafer  (issue #4)
    def value_by_category(self):
        """Return a dict {category: total stock value of that category}."""
        raise NotImplementedError("value_by_category - Ali, issue #4")

    # Owner: Mohamad Khanafer  (issue #4)
    def low_stock(self, limit):
        """Return a list of products with quantity <= limit."""
        raise NotImplementedError("low_stock - Ali, issue #4")


# ---------------------------------------------------------------------------
# Save and Load
# ---------------------------------------------------------------------------

# Owner: Karim Abou Issa  (issue #5)
def save_data(inventory, path):
    """Write every product to a JSON file. Return how many were saved."""
    raise NotImplementedError("save_data - Ali, issue #5")


# Owner: Karim Abou Issa  (issue #5)
def load_data(path):
    """Read the JSON file and rebuild the products.

    Return (inventory, error). On success error is None. If the file is
    missing or broken, return (None, "message") - never crash.
    """
    raise NotImplementedError("load_data - Ali, issue #5")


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
    print("Add product is not ready yet (issue #1).")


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
    print("Find product is not ready yet (issue #3).")


# Owner: Mohamad Khanafer  (issue #4)
def handle_report(inventory):
    print("Summary report is not ready yet (issue #4).")


# Owner: Karim Abou Issa  (issue #5)
def handle_save(inventory):
    print("Save is not ready yet (issue #5).")


# Owner: Karim Abou Issa  (issue #5)
def handle_load(inventory):
    """Return the inventory to use from now on (the old one if loading fails)."""
    print("Load is not ready yet (issue #5).")
    return inventory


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
