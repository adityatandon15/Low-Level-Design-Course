from abc import ABC, abstractmethod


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


class Persistence(ABC):

    @abstractmethod
    def save(self, cart: ShoppingCart) -> None:
        pass


class SQLPersistence(Persistence):

    def save(self, cart: ShoppingCart) -> None:
        print("Saving shopping cart to SQL DB...")


class MongoPersistence(Persistence):

    def save(self, cart: ShoppingCart) -> None:
        print("Saving shopping cart to MongoDB...")


class FilePersistence(Persistence):

    def save(self, cart: ShoppingCart) -> None:
        print("Saving shopping cart to a file...")


# Main Execution
def main():
    cart = ShoppingCart()
    cart.add_product(Product("Laptop", 50000.0))
    cart.add_product(Product("Mouse", 2000.0))

    printer = ShoppingCartPrinter(cart)
    printer.print_invoice()

    db: Persistence = SQLPersistence()
    mongo: Persistence = MongoPersistence()
    file: Persistence = FilePersistence()

    db.save(cart)  # Save to SQL database
    mongo.save(cart)  # Save to MongoDB
    file.save(cart)  # Save to File


if __name__ == "__main__":
    main()
