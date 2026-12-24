from models.MenuItem import MenuItem


class Restaurant:
    __next_restaurant_id = 0

    def __init__(self, name: str, location: str):
        self.__name = name
        self.__location = location
        self.__menu: list[MenuItem] = []
        Restaurant.__next_restaurant_id += 1
        self.__restaurant_id = Restaurant.__next_restaurant_id

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, n: str) -> None:
        self.__name = n

    @property
    def location(self) -> str:
        return self.__location

    @location.setter
    def location(self, loc: str) -> None:
        self.__location = loc

    def add_menu_item(self, item: MenuItem) -> None:
        self.__menu.append(item)

    @property
    def menu(self) -> list[MenuItem]:
        return self.__menu
