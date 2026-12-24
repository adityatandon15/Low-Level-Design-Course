from models.Order import Order


class PickupOrder(Order):

    def __init__(self):
        super().__init__()
        self.__restaurant_address = ""

    def get_type(self) -> str:
        return "Pickup"

    @property
    def restaurant_address(self) -> str:
        return self.__restaurant_address

    @restaurant_address.setter
    def restaurant_address(self, addr: str) -> None:
        self.__restaurant_address = addr
