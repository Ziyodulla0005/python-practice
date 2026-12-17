import unittest

from inventory import Inventory


class InventoryTests(unittest.TestCase):
    def setUp(self):
        self.stock = Inventory()

    def test_add_item(self):
        self.stock.add_item("apple", 5)
        self.stock.add_item("apple", 2)
        self.assertEqual(self.stock.quantity("apple"), 7)

    def test_add_item_rejects_zero(self):
        with self.assertRaises(ValueError):
            self.stock.add_item("apple", 0)

    def test_remove_item(self):
        self.stock.add_item("apple", 5)
        self.stock.remove_item("apple", 5)
        self.assertEqual(self.stock.quantity("apple"), 0)
        with self.assertRaises(ValueError):
            self.stock.remove_item("apple")

    def test_total_and_low_stock(self):
        self.stock.add_item("apple", 10)
        self.stock.add_item("pear", 2)
        self.assertEqual(self.stock.total_items(), 12)
        self.assertEqual(self.stock.low_stock(), ["pear"])


if __name__ == "__main__":
    unittest.main()
