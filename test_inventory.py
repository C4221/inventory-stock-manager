"""
Unit tests for the Inventory and Stock Manager.

Run with:  python -m unittest -v

Each person adds a test class for the code they own. Nothing here touches the
network, and the file tests work on a temp copy instead of the real
sample_data.json.
"""

import json
import os
import tempfile
import unittest
from unittest.mock import patch

from inventory import (
    Product, Inventory,
    read_int, read_float,
    handle_sell, handle_report, handle_save, handle_load,
    save_data, load_data, handle_add, handle_find, handle_edit,
)


# Owner: Ali Mohamad Dirani  (issue #2)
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

    # --- sell() ---

    def test_sell_valid(self):
        value = self.cable.sell(5)
        self.assertAlmostEqual(value, 22.5)
        self.assertEqual(self.cable.quantity, 35)

    def test_sell_exactly_all_stock(self):
        value = self.cable.sell(40)
        self.assertAlmostEqual(value, 180.0)
        self.assertEqual(self.cable.quantity, 0)

    def test_sell_one_more_than_stock(self):
        with self.assertRaises(ValueError):
            self.cable.sell(41)
        self.assertEqual(self.cable.quantity, 40)   # unchanged

    def test_sell_zero(self):
        with self.assertRaises(ValueError):
            self.cable.sell(0)
        self.assertEqual(self.cable.quantity, 40)

    def test_sell_negative(self):
        with self.assertRaises(ValueError):
            self.cable.sell(-3)
        self.assertEqual(self.cable.quantity, 40)

    def test_sell_out_of_stock_product(self):
        pens = Product("P005", "Blue Pens", "Stationery", 3.4, 0)
        with self.assertRaises(ValueError):
            pens.sell(1)


# Owner: Ali Mohamad Dirani  (issue #2)
class TestSellMenu(unittest.TestCase):
    """Runs the real menu action with typed answers replaced by a list."""

    def setUp(self):
        self.inventory = Inventory()
        # add directly so this test does not depend on add_product
        self.inventory.products["P010"] = Product("P010", "Office Chair", "Furniture", 89.0, 2)

    def run_sell(self, answers):
        with patch("builtins.input", side_effect=answers), \
             patch("builtins.print") as fake_print:
            handle_sell(self.inventory)
        return " ".join(str(call.args) for call in fake_print.call_args_list)

    def test_menu_sell_valid(self):
        output = self.run_sell(["P010", "2", ""])
        self.assertIn("$178.00", output)
        self.assertEqual(self.inventory.products["P010"].quantity, 0)

    def test_menu_sell_unknown_id(self):
        output = self.run_sell(["P999", ""])
        self.assertIn("No product", output)

    def test_menu_sell_text_quantity(self):
        output = self.run_sell(["P010", "two", ""])
        self.assertIn("whole number", output)
        self.assertEqual(self.inventory.products["P010"].quantity, 2)

    def test_menu_sell_too_many(self):
        output = self.run_sell(["P010", "3", ""])
        self.assertIn("only 2 in stock", output)
        self.assertEqual(self.inventory.products["P010"].quantity, 2)

    def test_menu_sell_an_order_of_two_lines(self):
        self.inventory.add_product(Product("P001", "Cable", "Electronics", 4.5, 10))
        output = self.run_sell(["P001", "2", "P010", "1", ""])
        self.assertIn("Order accepted", output)
        self.assertEqual(self.inventory.products["P001"].quantity, 8)
        self.assertEqual(self.inventory.products["P010"].quantity, 1)

    def test_menu_sell_rejects_the_whole_order(self):
        self.inventory.add_product(Product("P001", "Cable", "Electronics", 4.5, 10))
        output = self.run_sell(["P001", "2", "P010", "99", ""])
        self.assertIn("Order rejected", output)
        self.assertEqual(self.inventory.products["P001"].quantity, 10)
        self.assertEqual(self.inventory.products["P010"].quantity, 2)

    def test_menu_sell_empty_order(self):
        output = self.run_sell([""])
        self.assertIn("empty", output)


# Owner: Ali Mohamad Dirani  (issues #21 and #22)
class TestOrderSales(unittest.TestCase):

    def setUp(self):
        self.inventory = Inventory()
        self.inventory.add_product(Product("P001", "USB-C Cable", "Electronics", 4.5, 40))
        self.inventory.add_product(Product("P002", "Wireless Mouse", "Electronics", 12.99, 15))

    def test_sell_order_totals_the_lines(self):
        accepted, total = self.inventory.sell_order([("P001", 5), ("P002", 2)])
        self.assertTrue(accepted)
        self.assertAlmostEqual(total, 22.5 + 25.98)
        self.assertEqual(self.inventory.find_by_id("P001").quantity, 35)

    def test_sell_order_changes_nothing_when_a_later_line_fails(self):
        accepted, message = self.inventory.sell_order([("P001", 5), ("P002", 99)])
        self.assertFalse(accepted)
        self.assertIn("only 15 in stock", message)
        self.assertEqual(self.inventory.find_by_id("P001").quantity, 40)
        self.assertEqual(self.inventory.find_by_id("P002").quantity, 15)

    def test_sell_order_adds_up_repeated_lines(self):
        accepted, _ = self.inventory.sell_order([("P001", 5), ("P001", 5)])
        self.assertTrue(accepted)
        self.assertEqual(self.inventory.find_by_id("P001").quantity, 30)

    def test_sell_order_rejects_repeated_lines_over_stock(self):
        accepted, _ = self.inventory.sell_order([("P002", 10), ("P002", 10)])
        self.assertFalse(accepted)
        self.assertEqual(self.inventory.find_by_id("P002").quantity, 15)

    def test_sell_order_unknown_id(self):
        accepted, message = self.inventory.sell_order([("P999", 1)])
        self.assertFalse(accepted)
        self.assertIn("no product", message)

    def test_sell_order_rejects_a_zero_line(self):
        accepted, _ = self.inventory.sell_order([("P001", 0)])
        self.assertFalse(accepted)

    def test_units_sold_counts_up(self):
        self.inventory.sell_order([("P001", 5)])
        self.assertEqual(self.inventory.find_by_id("P001").units_sold, 5)

    def test_top_sellers_lists_every_tie(self):
        self.inventory.sell_order([("P001", 5), ("P002", 5)])
        self.assertEqual([p.id for p in self.inventory.top_sellers()], ["P001", "P002"])
        self.inventory.sell_order([("P002", 1)])
        self.assertEqual([p.id for p in self.inventory.top_sellers()], ["P002"])

    def test_top_sellers_empty_when_nothing_has_sold(self):
        self.assertEqual(self.inventory.top_sellers(), [])

    def test_units_sold_survives_a_save_and_load(self):
        self.inventory.sell_order([("P001", 3)])
        copy = Product.from_dict(self.inventory.find_by_id("P001").to_dict())
        self.assertEqual(copy.units_sold, 3)


# Owner: Karim Abou Issa (read_int, read_text) and Ali Mohamad Dirani (read_float)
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
# Owner: Karim Abou Issa
class TestInventoryBasics(unittest.TestCase):

    def test_new_inventory_is_empty(self):
        self.assertEqual(Inventory().products, {})

    def test_find_by_id_unknown(self):
        self.assertIsNone(Inventory().find_by_id("P999"))


# Owner: Mohamad Khanafer  (issues #1 and #3)
class TestAddAndFind(unittest.TestCase):
    """Tests for add_product, remove_product and find_by_name."""

    def setUp(self):
        self.inventory = Inventory()
        self.cable = Product("P001", "USB-C Cable", "Electronics", 4.5, 40)

    def test_add_product(self):
        self.assertTrue(self.inventory.add_product(self.cable))
        self.assertIs(self.inventory.find_by_id("P001"), self.cable)

    def test_add_product_duplicate_id_keeps_the_old_one(self):
        self.inventory.add_product(self.cable)
        other = Product("P001", "Other Cable", "Kitchen", 1.0, 1)
        self.assertFalse(self.inventory.add_product(other))
        self.assertEqual(self.inventory.find_by_id("P001").name, "USB-C Cable")

    def test_remove_product(self):
        self.inventory.add_product(self.cable)
        self.assertIs(self.inventory.remove_product("P001"), self.cable)
        self.assertIsNone(self.inventory.remove_product("P001"))

    def test_find_by_name_ignores_case(self):
        self.inventory.add_product(self.cable)
        self.inventory.add_product(Product("P002", "Wireless Mouse", "Electronics", 12.99, 15))
        self.assertEqual([p.id for p in self.inventory.find_by_name("cable")], ["P001"])
        self.assertEqual([p.id for p in self.inventory.find_by_name("MOUSE")], ["P002"])

    def test_find_by_name_matches_part_of_a_word(self):
        self.inventory.add_product(self.cable)
        self.assertEqual([p.id for p in self.inventory.find_by_name("able")], ["P001"])

    def test_find_by_name_no_match(self):
        self.inventory.add_product(self.cable)
        self.assertEqual(self.inventory.find_by_name("laptop"), [])

    def test_find_by_name_blank_text(self):
        self.inventory.add_product(self.cable)
        self.assertEqual(self.inventory.find_by_name("   "), [])


# ---------------------------------------------------------------------------


# Owner: Mohamad Khanafer  (issue #4)
class TestReport(unittest.TestCase):

    def setUp(self):
        self.inventory = Inventory()
        self.inventory.add_product(Product("P001", "USB-C Cable", "Electronics", 4.5, 40, 10))
        self.inventory.add_product(Product("P004", "A4 Notebook", "Stationery", 2.25, 60, 20))
        self.inventory.add_product(Product("P010", "Office Chair", "Furniture", 89.0, 2, 5))

    def test_total_value(self):
        self.assertAlmostEqual(self.inventory.total_value(), 493.0)

    def test_total_value_of_empty_inventory(self):
        self.assertEqual(Inventory().total_value(), 0)

    def test_value_by_category(self):
        self.assertEqual(self.inventory.value_by_category(),
                         {"Electronics": 180.0, "Stationery": 135.0, "Furniture": 178.0})

    def test_restock_list_only_has_products_below_their_own_minimum(self):
        restock = self.inventory.restock_list()
        self.assertEqual([product.id for product, _ in restock], ["P010"])
        self.assertEqual(restock[0][1], 3)

    def test_restock_list_of_empty_inventory(self):
        self.assertEqual(Inventory().restock_list(), [])


# Owner: Mohamad Khanafer  (issue #19)
class TestMinimumStock(unittest.TestCase):

    def setUp(self):
        self.product = Product("P010", "Office Chair", "Furniture", 89.0, 2, 5)

    def test_is_low_only_below_the_minimum(self):
        self.assertTrue(self.product.is_low())
        self.product.quantity = 5
        self.assertFalse(self.product.is_low())

    def test_units_needed(self):
        self.assertEqual(self.product.units_needed(), 3)
        self.product.quantity = 9
        self.assertEqual(self.product.units_needed(), 0)

    def test_minimum_survives_a_save_and_load(self):
        copy = Product.from_dict(self.product.to_dict())
        self.assertEqual(copy.min_stock, 5)

    def test_from_dict_defaults_the_minimum_to_zero(self):
        data = {"id": "P001", "name": "Cable", "category": "Electronics",
                "price": 1.0, "quantity": 2}
        self.assertEqual(Product.from_dict(data).min_stock, 0)


# Owner: Mohamad Khanafer  (issue #20)
class TestEditProduct(unittest.TestCase):

    def setUp(self):
        self.inventory = Inventory()
        self.inventory.add_product(Product("P001", "USB-C Cable", "Electronics", 4.5, 40, 10))

    def test_edit_changes_only_the_given_fields(self):
        self.assertTrue(self.inventory.edit_product("P001", price=5.0, min_stock=25))
        product = self.inventory.find_by_id("P001")
        self.assertEqual(product.price, 5.0)
        self.assertEqual(product.min_stock, 25)
        self.assertEqual(product.name, "USB-C Cable")
        self.assertEqual(product.quantity, 40)

    def test_edit_unknown_id(self):
        self.assertFalse(self.inventory.edit_product("P999", price=1.0))

    def test_edit_price_refuses_inf(self):
        # the edit reader used to let float("inf") through and store it
        answers = ["P001", "", "", "inf", "", ""]
        with patch("builtins.input", side_effect=answers), \
             patch("builtins.print") as fake_print:
            handle_edit(self.inventory)
        self.assertIn("Nothing was changed",
                      " ".join(str(call.args) for call in fake_print.call_args_list))
        self.assertEqual(self.inventory.find_by_id("P001").price, 4.5)


# Owner: Mohamad Khanafer  (issue #4)
class TestReportMenu(unittest.TestCase):
    """Runs the real menu action and checks what it printed."""

    def run_report(self, inventory):
        with patch("builtins.print") as fake_print:
            handle_report(inventory)
        return " ".join(str(call.args) for call in fake_print.call_args_list)

    def test_report_with_no_products(self):
        output = self.run_report(Inventory())
        self.assertIn("$0.00", output)

    def test_report_shows_top_sellers(self):
        inventory = Inventory()
        inventory.add_product(Product("P001", "Cable", "Electronics", 4.5, 10))
        inventory.sell_order([("P001", 2)])
        output = self.run_report(inventory)
        self.assertIn("Top sellers (2 sold): P001", output)

    def test_report_totals_the_sample_data(self):
        inventory = Inventory()
        with open("sample_data.json", encoding="utf-8") as handle:
            for record in json.load(handle):
                inventory.add_product(Product.from_dict(record))
        output = self.run_report(inventory)
        self.assertIn("$1052.35", output)
        self.assertIn("Electronics", output)
        self.assertIn("P010", output)


# ---------------------------------------------------------------------------


# Owner: Ali Mohamad Dirani  (issue #5)
class TestSaveAndLoad(unittest.TestCase):
    """Each test writes into its own temporary file."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "data.json")
        self.inventory = Inventory()
        self.inventory.add_product(Product("P001", "USB-C Cable", "Electronics", 4.5, 40))

    def tearDown(self):
        self.tmp.cleanup()

    def write_file(self, text):
        with open(self.path, "w", encoding="utf-8") as handle:
            handle.write(text)

    def test_save_returns_the_count_and_writes_the_file(self):
        self.assertEqual(save_data(self.inventory, self.path), 1)
        self.assertTrue(os.path.exists(self.path))

    def test_save_then_load_round_trip(self):
        save_data(self.inventory, self.path)
        loaded, error = load_data(self.path)
        self.assertIsNone(error)
        self.assertEqual(loaded.find_by_id("P001").name, "USB-C Cable")
        self.assertEqual(loaded.find_by_id("P001").quantity, 40)

    def test_load_missing_file(self):
        loaded, error = load_data(self.path)
        self.assertIsNone(loaded)
        self.assertIn("not found", error)

    def test_load_broken_json(self):
        self.write_file("{not json")
        loaded, error = load_data(self.path)
        self.assertIsNone(loaded)
        self.assertIn("valid JSON", error)

    def test_load_rejects_something_that_is_not_a_list(self):
        self.write_file('{"not": "a list"}')
        loaded, error = load_data(self.path)
        self.assertIsNone(loaded)
        self.assertIn("list of products", error)

    def test_load_rejects_a_duplicate_id(self):
        record = {"id": "P001", "name": "Cable", "category": "Electronics",
                  "price": 4.5, "quantity": 1}
        self.write_file(json.dumps([record, record]))
        loaded, error = load_data(self.path)
        self.assertIsNone(loaded)
        self.assertIn("duplicate", error)

    def test_handle_load_keeps_the_records_when_the_file_is_missing(self):
        with patch("inventory.DATA_FILE", self.path), patch("builtins.print") as fake:
            result = handle_load(self.inventory)
        self.assertIs(result, self.inventory)
        self.assertIn("Could not load", " ".join(str(c.args) for c in fake.call_args_list))

    def test_handle_save_writes_the_data_file(self):
        with patch("inventory.DATA_FILE", self.path), patch("builtins.print"):
            handle_save(self.inventory)
        self.assertTrue(os.path.exists(self.path))

    def test_handle_save_with_nothing_to_save(self):
        with patch("inventory.DATA_FILE", self.path), patch("builtins.print") as fake:
            handle_save(Inventory())
        self.assertIn("nothing to save", " ".join(str(c.args) for c in fake.call_args_list))


# Owner: Mohamad Khanafer  (issues #1 and #3)
class TestAddFindMenu(unittest.TestCase):
    """Runs the real menu actions with typed answers replaced by a list."""

    def setUp(self):
        self.inventory = Inventory()
        self.inventory.add_product(Product("P001", "USB-C Cable", "Electronics", 4.5, 40))

    def run_action(self, action, answers):
        with patch("builtins.input", side_effect=answers), \
             patch("builtins.print") as fake_print:
            action(self.inventory)
        return " ".join(str(call.args) for call in fake_print.call_args_list)

    def test_add_menu_adds_the_product(self):
        output = self.run_action(handle_add, ["P002", "Mouse", "Electronics", "12.99", "5", "10"])
        self.assertIn("Added Mouse (P002)", output)
        self.assertIsNotNone(self.inventory.find_by_id("P002"))
        self.assertEqual(self.inventory.find_by_id("P002").min_stock, 10)

    def test_edit_menu_keeps_blank_answers(self):
        output = self.run_action(handle_edit, ["P001", "", "", "6.00", "", ""])
        self.assertIn("Updated", output)
        self.assertEqual(self.inventory.find_by_id("P001").price, 6.0)
        self.assertEqual(self.inventory.find_by_id("P001").name, "USB-C Cable")

    def test_add_menu_rejects_a_duplicate_id(self):
        output = self.run_action(handle_add, ["P001"])
        self.assertIn("already used", output)

    def test_add_menu_rejects_a_bad_price(self):
        output = self.run_action(handle_add, ["P003", "Tape", "Stationery", "abc"])
        self.assertIn("Price must be", output)
        self.assertIsNone(self.inventory.find_by_id("P003"))

    def test_add_menu_rejects_a_bad_quantity(self):
        output = self.run_action(handle_add, ["P004", "Tape", "Stationery", "2.5", "-1"])
        self.assertIn("Quantity must be", output)
        self.assertIsNone(self.inventory.find_by_id("P004"))

    def test_find_menu_shows_an_exact_id(self):
        output = self.run_action(handle_find, ["P001"])
        self.assertIn("USB-C Cable", output)

    def test_find_menu_matches_part_of_a_name_ignoring_case(self):
        output = self.run_action(handle_find, ["cable"])
        self.assertIn("USB-C Cable", output)

    def test_find_menu_no_match(self):
        output = self.run_action(handle_find, ["laptop"])
        self.assertIn("No product matches", output)


if __name__ == "__main__":
    unittest.main()
