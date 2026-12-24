from models.Cart import Cart


class User:

    def __init__(self, user_id: int, name: str, address: str):
        self.__user_id = user_id
        self.__name = name
        self.__address = address
        self.__cart = Cart()

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, n: str) -> None:
        self.__name = n

    @property
    def address(self) -> str:
        return self.__address

    @address.setter
    def address(self, a: str) -> None:
        self.__address = a

    @property
    def cart(self) -> Cart:
        return self.__cart
