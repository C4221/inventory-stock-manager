"""
Unit tests for the Inventory and Stock Manager.

Run with:  python -m unittest -v

Each person adds a test class for the code they own.
"""

import unittest
from unittest.mock import patch

from inventory import Product, Inventory, read_int, read_float


# Owner: Karim Abou Issa
class TestProduct(unittest.TestCase):

    def setUp(self):
        self.cable = Product("P001", "USB-C Cable", "Electronics", 4.5, 40)

    def test_stock_value(self):
        self.assertAlmostEqual(self.cable.stock_value(), 180.0)

    def test_stock_value_out_of_stock(self):
        pens = Product("P005", "Blue Pens", "Stationery", 3.4, 0)
        self.assertEqual(pens.stock_value(), 0)

    def test_to_dict_and_back(self):
        copy = Product.from_dict(self.cable.to_dict())
        self.assertEqual(copy.id, "P001")
        self.assertEqual(copy.price, 4.5)
        self.assertEqual(copy.quantity, 40)

    def test_from_dict_converts_text_numbers(self):
        data = {"id": "P002", "name": "Mouse", "category": "Electronics",
                "price": "12.99", "quantity": "15"}
        mouse = Product.from_dict(data)
        self.assertEqual(mouse.price, 12.99)
        self.assertEqual(mouse.quantity, 15)

    def test_from_dict_rejects_negative_quantity(self):
        data = {"id": "P003", "name": "Adapter", "category": "Electronics",
                "price": 8.75, "quantity": -1}
        with self.assertRaises(ValueError):
            Product.from_dict(data)

    def test_from_dict_rejects_missing_field(self):
        with self.assertRaises(KeyError):
            Product.from_dict({"id": "P004", "name": "Notebook"})


# Owner: Karim Abou Issa
class TestInputHelpers(unittest.TestCase):

    @patch("builtins.input", return_value=" 7 ")
    def test_read_int_valid(self, _):
        self.assertEqual(read_int("> "), 7)

    @patch("builtins.input", return_value="seven")
    def test_read_int_text(self, _):
        self.assertIsNone(read_int("> "))

    @patch("builtins.input", return_value="2.5")
    def test_read_int_decimal(self, _):
        self.assertIsNone(read_int("> "))

    @patch("builtins.input", return_value="4.75")
    def test_read_float_valid(self, _):
        self.assertEqual(read_float("> "), 4.75)

    @patch("builtins.input", return_value="abc")
    def test_read_float_text(self, _):
        self.assertIsNone(read_float("> "))

    @patch("builtins.input", return_value="nan")
    def test_read_float_nan(self, _):
        self.assertIsNone(read_float("> "))


# Shared
class TestInventoryBasics(unittest.TestCase):

    def test_new_inventory_is_empty(self):
        self.assertEqual(Inventory().products, {})

    def test_find_by_id_unknown(self):
        self.assertIsNone(Inventory().find_by_id("P999"))


# Owner: Mohamad Khanafer  (issues #1 and #3)
class TestAddAndFind(unittest.TestCase):
    """Tests for add_product, remove_product and find_by_name go here."""


# ---------------------------------------------------------------------------


# Owner: Ali Dirani  (issues #4 and #5)
class TestReportAndFiles(unittest.TestCase):
    """Tests for total_value, value_by_category, low_stock,
    save_data and load_data go here."""


if __name__ == "__main__":
    unittest.main()
