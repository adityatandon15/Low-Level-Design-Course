# Product class representing any item in eCommerce.
class Product:

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price


# 1. ShoppingCart: Only responsible for Cart related business logic.
class ShoppingCart:

    def __init__(self):
        self.__products: list[Product] = []

    def add_product(self, p: Product) -> None:
        self.__products.append(p)

    @property
    def products(self) -> list[Product]:
        return self.__products

    # Calculates total price in cart.
    def calculate_total(self) -> float:
        total = 0.0
        for p in self.__products:
            total += p.price
        return total


# 2. ShoppingCartPrinter: Only responsible for printing invoices
class ShoppingCartPrinter:

    def __init__(self, cart: ShoppingCart):
        self.__cart = cart

    def print_invoice(self) -> None:
        print("Shopping Cart Invoice:")
        for p in self.__cart.products:
            print(f"{p.name} - Rs {p.price}")
        print(f"Total: Rs {self.__cart.calculate_total()}")


# 3. ShoppingCartStorage: Only responsible for saving cart to DB
class ShoppingCartStorage:

    def __init__(self, cart: ShoppingCart):
        self.__cart = cart

    def save_to_sql_database(self) -> None:
        print("Saving shopping cart to SQL DB...")

    def save_to_mongo_database(self) -> None:
        print("Saving shopping cart to Mongo DB...")

    def save_to_file(self) -> None:
        print("Saving shopping cart to File...")


# Main Execution
def main():
    cart = ShoppingCart()

    cart.add_product(Product("Laptop", 50000.0))
    cart.add_product(Product("Mouse", 2000.0))

    printer = ShoppingCartPrinter(cart)
    printer.print_invoice()

    db = ShoppingCartStorage(cart)
    db.save_to_sql_database()


if __name__ == "__main__":
    main()
