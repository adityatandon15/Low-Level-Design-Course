from models.Order import Order


# Singleton
class OrderManager:
    _instance: "OrderManager | None" = None

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__orders: list[Order] = []

    @classmethod
    def get_instance(cls) -> "OrderManager":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def add_order(self, order: Order) -> None:
        self.__orders.append(order)

    def list_orders(self) -> None:
        print("\n--- All Orders ---")
        for order in self.__orders:
            print(
                f"{order.get_type()} order for {order.user.name}"
                f" | Total: ₹{order.total}"
                f" | At: {order.scheduled}"
            )
