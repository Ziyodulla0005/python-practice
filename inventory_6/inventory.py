class Inventory:
    def __init__(self):
        self.items = {}

    def add_item(self, name, quantity=1):
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        self.items[name] = self.items.get(name, 0) + quantity

    def remove_item(self, name, quantity=1):
        if self.items.get(name, 0) < quantity:
            raise ValueError(f"Not enough {name} in stock")
        self.items[name] -= quantity
        if self.items[name] == 0:
            del self.items[name]

    def remove_item(self, name, quantity=1):
        if self.items.get(name, 0) < quantity:
            raise ValueError(f"Not enough {name} in stock")
        self.items[name] -= quantity
        if self.items[name] == 0:
            del self.items[name]

    def quantity(self, name):
        return self.items.get(name, 0)

    def total_items(self):
        return sum(self.items.values())

    def quantity(self, name):
        return self.items.get(name, 0)

    def total_items(self):
        return sum(self.items.values())

    def low_stock(self, threshold=5):
        return sorted(name for name, qty in self.items.items() if qty <= threshold)

    def low_stock(self, threshold=5):
        return sorted(name for name, qty in self.items.items() if qty <= threshold)


if __name__ == "__main__":
    stock = Inventory()
    stock.add_item("apple", 10)
    stock.add_item("pear", 3)
    stock.remove_item("apple", 4)
    print("Total items:", stock.total_items())
    print("Low stock:", stock.low_stock())
