from abc import ABC, abstractmethod

from models.MenuItem import MenuItem
from models.Restaurant import Restaurant
from models.User import User
from strategies.PaymentStrategy import PaymentStrategy


class Order(ABC):
    __next_order_id = 0

    def __init__(self):
        self._user: User | None = None
        self._restaurant: Restaurant | None = None
        self._items: list[MenuItem] = []
        self._payment_strategy: PaymentStrategy | None = None
        self._total = 0.0
        self._scheduled = ""
        Order.__next_order_id += 1
        self._order_id = Order.__next_order_id

    def process_payment(self) -> bool:
        if self._payment_strategy is not None:
            self._payment_strategy.pay(self._total)
            return True
        else:
            print("Please choose a payment mode first")
            return False

    @abstractmethod
    def get_type(self) -> str:
        pass

    # Getters and Setters
    @property
    def order_id(self) -> int:
        return self._order_id

    @property
    def user(self) -> User | None:
        return self._user

    @user.setter
    def user(self, u: User) -> None:
        self._user = u

    @property
    def restaurant(self) -> Restaurant | None:
        return self._restaurant

    @restaurant.setter
    def restaurant(self, r: Restaurant) -> None:
        self._restaurant = r

    @property
    def items(self) -> list[MenuItem]:
        return self._items

    @items.setter
    def items(self, its: list[MenuItem]) -> None:
        self._items = its
        self._total = 0.0
        for i in self._items:
            self._total += i.price

    # Write-only, like setPaymentStrategy() in the Java version
    def set_payment_strategy(self, p: PaymentStrategy) -> None:
        self._payment_strategy = p

    @property
    def scheduled(self) -> str:
        return self._scheduled

    @scheduled.setter
    def scheduled(self, s: str) -> None:
        self._scheduled = s

    @property
    def total(self) -> float:
        return self._total

    @total.setter
    def total(self, total: float) -> None:
        self._total = total
