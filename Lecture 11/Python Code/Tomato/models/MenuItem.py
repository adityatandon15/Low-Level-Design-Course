class MenuItem:

    def __init__(self, code: str, name: str, price: int):
        self.__code = code
        self.__name = name
        self.__price = price

    @property
    def code(self) -> str:
        return self.__code

    @code.setter
    def code(self, c: str) -> None:
        self.__code = c

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, n: str) -> None:
        self.__name = n

    @property
    def price(self) -> int:
        return self.__price

    @price.setter
    def price(self, p: int) -> None:
        self.__price = p
