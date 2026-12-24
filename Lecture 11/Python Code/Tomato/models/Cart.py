import sys

from models.MenuItem import MenuItem
from models.Restaurant import Restaurant


class Cart:

    def __init__(self):
        self.__restaurant: Restaurant | None = None
        self.__items: list[MenuItem] = []

    def add_item(self, item: MenuItem) -> None:
        if self.__restaurant is None:
            print("Cart: Set a restaurant before adding items.", file=sys.stderr)
            return
        self.__items.append(item)

    def get_total_cost(self) -> float:
        total = 0.0
        for it in self.__items:
            total += it.price
        return total

    def is_empty(self) -> bool:
        return self.__restaurant is None or not self.__items

    def clear(self) -> None:
        self.__items.clear()
        self.__restaurant = None

    @property
    def restaurant(self) -> Restaurant | None:
        return self.__restaurant

    @restaurant.setter
    def restaurant(self, r: Restaurant) -> None:
        self.__restaurant = r

    @property
    def items(self) -> list[MenuItem]:
        return self.__items
