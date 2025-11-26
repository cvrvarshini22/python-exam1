class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item_name, price, quantity=1):
        self.items.append((item_name, price, quantity))

    def remove_item(self, item_name):
        self.items = [item for item in self.items if item[0] != item_name]

    def calculate_total(self):
        return sum(price * qty for _, price, qty in self.items)

    def show_cart(self):
        for item in self.items:
            print(item)

cart = ShoppingCart()
cart.add_item("Apple", 1.5, 3)
cart.add_item("Banana", 0.5, 6)
print(cart.calculate_total())
cart.show_cart()
