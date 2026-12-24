from factories.OrderFactory import OrderFactory
from models.Cart import Cart
from models.DeliveryOrder import DeliveryOrder
from models.MenuItem import MenuItem
from models.Order import Order
from models.PickupOrder import PickupOrder
from models.Restaurant import Restaurant
from models.User import User
from strategies.PaymentStrategy import PaymentStrategy


class ScheduledOrderFactory(OrderFactory):

    def __init__(self, schedule_time: str):
        self.__schedule_time = schedule_time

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
        order: Order

        if order_type == "Delivery":
            delivery_order = DeliveryOrder()
            delivery_order.user_address = user.address
            order = delivery_order
        else:
            pickup_order = PickupOrder()
            pickup_order.restaurant_address = restaurant.location
            order = pickup_order

        order.user = user
        order.restaurant = restaurant
        order.items = menu_items
        order.set_payment_strategy(payment_strategy)
        order.scheduled = self.__schedule_time
        order.total = total_cost
        return order
