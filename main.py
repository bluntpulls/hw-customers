
class Product:
    def __init__(self, name, category, price, quantity):
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity

    def change_price(self, new_price):
        self.price = new_price

    def change_quantity(self, amount):
        self.quantity += amount


class Order:
    def __init__(self):
        self.products = []
        self.total_sum = 0

    def add_product(self, product, quantity):
        if product.quantity >= quantity:
            self.products.append((product, quantity))
            product.quantity -= quantity
            self.calculate_total()

    def calculate_total(self):
        self.total_sum = sum(product.price * quantity for product, quantity in self.products)


class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)


def load_products(filename):
    products = []

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            data = line.strip().split(",")
            products.append(Product(data[0], data[1], float(data[2]), int(data[3])))

    return products


def load_customers(filename):
    customers = []

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            data = line.strip().split(",")
            customers.append(Customer(data[0], data[1]))

    return customers


products = load_products("products.txt")
customers = load_customers("customers.txt")

order1 = Order()
order1.add_product(products[0], 2)

customers[0].add_order(order1)

print("Програма працює!")
