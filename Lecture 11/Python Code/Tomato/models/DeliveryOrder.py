from models.Order import Order


class DeliveryOrder(Order):

    def __init__(self):
        super().__init__()
        self.__user_address = ""

    def get_type(self) -> str:
        return "Delivery"

    @property
    def user_address(self) -> str:
        return self.__user_address

    @user_address.setter
    def user_address(self, addr: str) -> None:
        self.__user_address = addr
