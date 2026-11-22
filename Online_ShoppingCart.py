class Product:
    def __init__(self, name, price, currency):
        self.name = name
        self.__price = price 
        self.currency = currency

    def get_price(self):
        return self.__price

    def set_price(self, new_price):
        if new_price < 0:
            print("Price cannot be negative.")
        else:
            self.__price = new_price

class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.__quantity = quantity 

    def get_quantity(self):
        return self.__quantity

    def set_quantity(self, new_quantity):
        if new_quantity < 0:
            print("Quantity cannot be negative.")
        else:
            self.__quantity = new_quantity

class ShoppingCart:
    def __init__(self):
        self.items = []
        self.checked_out = False

    def add_item(self, product, quantity):
        if self.checked_out:
            print("Cannot add items after checkout.")
            return
        if quantity < 0:
            print("Quantity cannot be negative.")
            return
        cart_item = CartItem(product, quantity)
        self.items.append(cart_item)

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item.product.get_price() * item.get_quantity()
        return total

    def checkout(self):
        if self.checked_out:
            print("Already checked out.")
            return
        print("Checkout Summary:")
        for item in self.items:
            print(f"{item.product.name} - {item.get_quantity()} x {item.product.get_price()} {item.product.currency}")
        total = self.calculate_total()
        print(f"Total: {total} {self.items[0].product.currency if self.items else ''}")
        self.checked_out = True

product1 = Product("Laptop", 1000, "euros")
product2 = Product("Mouse", 50, "euros")
cart = ShoppingCart()
cart.add_item(product1, 1)
cart.add_item(product2, 2)
cart.checkout()     
