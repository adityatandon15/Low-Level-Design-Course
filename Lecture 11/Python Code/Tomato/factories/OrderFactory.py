from abc import ABC, abstractmethod

from models.Cart import Cart
from models.MenuItem import MenuItem
from models.Order import Order
from models.Restaurant import Restaurant
from models.User import User
from strategies.PaymentStrategy import PaymentStrategy


class OrderFactory(ABC):

    @abstractmethod
    def create_order(
        self,
        user: User,
        cart: Cart,
        restaurant: Restaurant,
        menu_items: list[MenuItem],
        payment_strategy: PaymentStrategy,
        total_cost: float,
        order_type: str,
    ) -> Order:
        pass
