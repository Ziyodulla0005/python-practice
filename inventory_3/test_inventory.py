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


if __name__ == "__main__":
    unittest.main()
