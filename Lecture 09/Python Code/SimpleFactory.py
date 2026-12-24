from abc import ABC, abstractmethod


# --- Burger Interface ---
class Burger(ABC):

    @abstractmethod
    def prepare(self) -> None:
        pass


# --- Concrete Burger Implementations ---
class BasicBurger(Burger):

    def prepare(self) -> None:
        print("Preparing Basic Burger with bun, patty, and ketchup!")


class StandardBurger(Burger):

    def prepare(self) -> None:
        print("Preparing Standard Burger with bun, patty, cheese, and lettuce!")


class PremiumBurger(Burger):

    def prepare(self) -> None:
        print("Preparing Premium Burger with gourmet bun, premium patty, cheese, lettuce, and secret sauce!")


# --- Burger Factory ---
class BurgerFactory:

    def create_burger(self, type: str) -> Burger | None:
        if type.lower() == "basic":
            return BasicBurger()
        elif type.lower() == "standard":
            return StandardBurger()
        elif type.lower() == "premium":
            return PremiumBurger()
        else:
            print("Invalid burger type!")
            return None


# --- Main Execution ---
def main():
    type = "standard"

    my_burger_factory = BurgerFactory()

    burger = my_burger_factory.create_burger(type)

    if burger is not None:
        burger.prepare()


if __name__ == "__main__":
    main()
