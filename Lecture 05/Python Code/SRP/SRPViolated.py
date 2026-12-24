# Product class representing any item of any ECommerce.
class Product:

    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price


# Violating SRP: ShoppingCart is handling multiple responsibilities
class ShoppingCart:

    def __init__(self):
        self.__products: list[Product] = []

    def add_product(self, p: Product) -> None:
        self.__products.append(p)

    @property
    def products(self) -> list[Product]:
        return self.__products

    # 1. Calculates total price in cart.
    def calculate_total(self) -> float:
        total = 0.0
        for p in self.__products:
            total += p.price
        return total

    # 2. Violating SRP - Prints invoice (Should be in a separate class)
    def print_invoice(self) -> None:
        print("Shopping Cart Invoice:")
        for p in self.__products:
            print(f"{p.name} - Rs {p.price}")
        print(f"Total: Rs {self.calculate_total()}")

    # 3. Violating SRP - Saves to DB (Should be in a separate class)
    def save_to_database(self) -> None:
        print("Saving shopping cart to database...")


# Main Execution
def main():
    cart = ShoppingCart()

    cart.add_product(Product("Laptop", 50000.0))
    cart.add_product(Product("Mouse", 2000.0))

    cart.print_invoice()
    cart.save_to_database()


if __name__ == "__main__":
    main()
