import math
from abc import ABC, abstractmethod


# -------------------------------------------
# Product & Factory
# -------------------------------------------
class Product:

    def __init__(self, id: int, nm: str, pr: float):
        self.__sku = id
        self.__name = nm
        self.__price = pr

    @property
    def sku(self) -> int:
        return self.__sku

    @property
    def name(self) -> str:
        return self.__name

    @property
    def price(self) -> float:
        return self.__price


class ProductFactory:

    @staticmethod
    def create_product(sku: int) -> Product:
        # In reality product comes from DB
        if sku == 101:
            name = "Apple"
            price = 20.0
        elif sku == 102:
            name = "Banana"
            price = 10.0
        elif sku == 103:
            name = "Chocolate"
            price = 50.0
        elif sku == 201:
            name = "T-Shirt"
            price = 500.0
        elif sku == 202:
            name = "Jeans"
            price = 1000.0
        else:
            name = f"Item{sku}"
            price = 100.0
        return Product(sku, name, price)


# -------------------------------------------
# InventoryStore (Interface) & DbInventoryStore
# -------------------------------------------
class InventoryStore(ABC):

    @abstractmethod
    def add_product(self, prod: Product, qty: int) -> None:
        pass

    @abstractmethod
    def remove_product(self, sku: int, qty: int) -> None:
        pass

    @abstractmethod
    def check_stock(self, sku: int) -> int:
        pass

    @abstractmethod
    def list_available_products(self) -> list[Product]:
        pass


class DbInventoryStore(InventoryStore):

    def __init__(self):
        self.__stock: dict[int, int] = {}  # SKU -> quantity
        self.__products: dict[int, Product] = {}  # SKU -> Product

    def add_product(self, prod: Product, qty: int) -> None:
        sku = prod.sku
        if sku not in self.__products:
            self.__products[sku] = prod
        # else drop the extra prod instance
        self.__stock[sku] = self.__stock.get(sku, 0) + qty

    def remove_product(self, sku: int, qty: int) -> None:
        if sku not in self.__stock:
            return

        current_quantity = self.__stock[sku]
        remaining_quantity = current_quantity - qty
        if remaining_quantity > 0:
            self.__stock[sku] = remaining_quantity
        else:
            del self.__stock[sku]
            del self.__products[sku]

    def check_stock(self, sku: int) -> int:
        return self.__stock.get(sku, 0)

    def list_available_products(self) -> list[Product]:
        available: list[Product] = []
        for sku, qty in self.__stock.items():
            if qty > 0 and sku in self.__products:
                available.append(self.__products[sku])
        return available


# -------------------------------------------
# InventoryManager
# -------------------------------------------
class InventoryManager:

    def __init__(self, store: InventoryStore):
        self.__store = store

    def add_stock(self, sku: int, qty: int) -> None:
        prod = ProductFactory.create_product(sku)
        self.__store.add_product(prod, qty)
        print(f"[InventoryManager] Added SKU {sku} Qty {qty}")

    def remove_stock(self, sku: int, qty: int) -> None:
        self.__store.remove_product(sku, qty)

    def check_stock(self, sku: int) -> int:
        return self.__store.check_stock(sku)

    def get_available_products(self) -> list[Product]:
        return self.__store.list_available_products()


# -------------------------------------------
# Replenishment Strategy (Strategy Pattern)
# -------------------------------------------
class ReplenishStrategy(ABC):

    @abstractmethod
    def replenish(self, manager: InventoryManager, items_to_replenish: dict[int, int]) -> None:
        pass


class ThresholdReplenishStrategy(ReplenishStrategy):

    def __init__(self, threshold: int):
        self.__threshold = threshold

    def replenish(self, manager: InventoryManager, items_to_replenish: dict[int, int]) -> None:
        print("[ThresholdReplenish] Checking threshold...")
        for sku, qty_to_add in items_to_replenish.items():
            current = manager.check_stock(sku)
            if current < self.__threshold:
                manager.add_stock(sku, qty_to_add)
                print(f"  -> SKU {sku} was {current}, replenished by {qty_to_add}")


class WeeklyReplenishStrategy(ReplenishStrategy):

    def replenish(self, manager: InventoryManager, items_to_replenish: dict[int, int]) -> None:
        print("[WeeklyReplenish] Weekly replenishment triggered for inventory.")


# -------------------------------------------
# DarkStore (formerly Warehouse)
# -------------------------------------------
class DarkStore:

    def __init__(self, n: str, x_coord: float, y_coord: float):
        self.__name = n
        self.__x = x_coord  # location coordinates
        self.__y = y_coord

        # We could have made another factory called InventoryStoreFactory to get
        # DbInventoryStore by enum and hence make it loosely coupled.
        self.__inventory_manager = InventoryManager(DbInventoryStore())
        self.__replenish_strategy: ReplenishStrategy | None = None

    def distance_to(self, ux: float, uy: float) -> float:
        return math.sqrt((self.__x - ux) * (self.__x - ux) + (self.__y - uy) * (self.__y - uy))

    def run_replenishment(self, items_to_replenish: dict[int, int]) -> None:
        if self.__replenish_strategy is not None:
            self.__replenish_strategy.replenish(self.__inventory_manager, items_to_replenish)

    # Delegation Methods
    def get_all_products(self) -> list[Product]:
        return self.__inventory_manager.get_available_products()

    def check_stock(self, sku: int) -> int:
        return self.__inventory_manager.check_stock(sku)

    def remove_stock(self, sku: int, qty: int) -> None:
        self.__inventory_manager.remove_stock(sku, qty)

    def add_stock(self, sku: int, qty: int) -> None:
        self.__inventory_manager.add_stock(sku, qty)

    # Getters & Setters
    def set_replenish_strategy(self, strategy: ReplenishStrategy) -> None:
        self.__replenish_strategy = strategy

    @property
    def name(self) -> str:
        return self.__name

    @property
    def x_coordinate(self) -> float:
        return self.__x

    @property
    def y_coordinate(self) -> float:
        return self.__y

    @property
    def inventory_manager(self) -> InventoryManager:
        return self.__inventory_manager


# -------------------------------------------
# DarkStoreManager (Singleton)
# -------------------------------------------
class DarkStoreManager:
    _instance: "DarkStoreManager | None" = None

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__dark_stores: list[DarkStore] = []

    @classmethod
    def get_instance(cls) -> "DarkStoreManager":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def register_dark_store(self, ds: DarkStore) -> None:
        self.__dark_stores.append(ds)

    def get_nearby_dark_stores(self, ux: float, uy: float, max_distance: float) -> list[DarkStore]:
        # Python tuples replace the Pair helper class of the Java version
        dist_list: list[tuple[float, DarkStore]] = []
        for ds in self.__dark_stores:
            d = ds.distance_to(ux, uy)
            if d <= max_distance:
                dist_list.append((d, ds))
        dist_list.sort(key=lambda pair: pair[0])
        return [ds for _, ds in dist_list]


# -------------------------------------------
# User & Cart
# -------------------------------------------
class Cart:

    def __init__(self):
        self.items: list[tuple[Product, int]] = []

    def add_item(self, sku: int, qty: int) -> None:
        prod = ProductFactory.create_product(sku)
        self.items.append((prod, qty))
        print(f"[Cart] Added SKU {sku} ({prod.name}) x{qty}")

    def get_total(self) -> float:
        total = 0.0
        for prod, qty in self.items:
            total += prod.price * qty
        return total


class User:

    def __init__(self, n: str, x_coord: float, y_coord: float):
        self.name = n
        self.x = x_coord
        self.y = y_coord
        self.__cart = Cart()  # User owns a cart

    @property
    def cart(self) -> Cart:
        return self.__cart


# -------------------------------------------
# DeliveryPartner
# -------------------------------------------
class DeliveryPartner:

    def __init__(self, n: str):
        self.name = n


# -------------------------------------------
# Order & OrderManager (Singleton)
# -------------------------------------------
class Order:
    __next_id = 1

    def __init__(self, u: User):
        self.order_id = Order.__next_id
        Order.__next_id += 1
        self.user = u
        self.items: list[tuple[Product, int]] = []
        self.partners: list[DeliveryPartner] = []
        self.total_amount = 0.0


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

    def place_order(self, user: User, cart: Cart) -> None:
        print(f"\n[OrderManager] Placing Order for: {user.name}")

        requested_items = cart.items

        # 1) Find nearby dark stores within 5 KM
        max_dist = 5.0
        nearby_dark_stores = DarkStoreManager.get_instance().get_nearby_dark_stores(user.x, user.y, max_dist)

        if not nearby_dark_stores:
            print("  No dark stores within 5 KM. Cannot fulfill order.")
            return

        # 2) Check if closest store has all items
        first_store = nearby_dark_stores[0]
        all_in_first = True
        for prod, qty in requested_items:
            if first_store.check_stock(prod.sku) < qty:
                all_in_first = False
                break

        order = Order(user)

        # One delivery partner required...
        if all_in_first:
            print(f"  All items at: {first_store.name}")

            for prod, qty in requested_items:
                first_store.remove_stock(prod.sku, qty)
                order.items.append((prod, qty))

            order.total_amount = cart.get_total()
            order.partners.append(DeliveryPartner("Partner1"))
            print("  Assigned Delivery Partner: Partner1")

        # Multiple delivery partners required
        else:
            print("  Splitting order across stores...")
            all_items: dict[int, int] = {}
            for prod, qty in requested_items:
                all_items[prod.sku] = qty

            partner_id = 1
            for store in nearby_dark_stores:
                if not all_items:
                    break
                print(f"   Checking: {store.name}")
                to_erase: list[int] = []
                for sku, qty_needed in all_items.items():
                    available_qty = store.check_stock(sku)
                    if available_qty <= 0:
                        continue
                    taken_qty = min(available_qty, qty_needed)
                    store.remove_stock(sku, taken_qty)
                    print(f"     {store.name} supplies SKU {sku} x{taken_qty}")
                    order.items.append((ProductFactory.create_product(sku), taken_qty))
                    if qty_needed > taken_qty:
                        all_items[sku] = qty_needed - taken_qty
                    else:
                        to_erase.append(sku)
                for sku in to_erase:
                    del all_items[sku]
                if to_erase:
                    pname = f"Partner{partner_id}"
                    partner_id += 1
                    order.partners.append(DeliveryPartner(pname))
                    print(f"     Assigned: {pname} for {store.name}")

            if all_items:
                print("  Could not fulfill:")
                for sku, qty in all_items.items():
                    print(f"    SKU {sku} x{qty}")

            total = 0.0
            for prod, qty in order.items:
                total += prod.price * qty
            order.total_amount = total

        # Printing Order Summary
        print(f"\n[OrderManager] Order #{order.order_id} Summary:")
        print(f"  User: {user.name}\n  Items:")
        for prod, qty in order.items:
            print(f"    SKU {prod.sku} ({prod.name}) x{qty} @ ₹{prod.price}")
        print(f"  Total: ₹{order.total_amount}\n  Partners:")
        for dp in order.partners:
            print(f"    {dp.name}")
        print()

        self.__orders.append(order)

    def get_all_orders(self) -> list[Order]:
        return self.__orders


# -------------------------------------------
# Zepto Initialization & Main
# -------------------------------------------
class ZeptoHelper:

    @staticmethod
    def show_all_items(user: User) -> None:
        print(f"\n[Zepto] All Available products within 5 KM for {user.name}:")
        ds_manager = DarkStoreManager.get_instance()
        nearby_stores = ds_manager.get_nearby_dark_stores(user.x, user.y, 5.0)
        sku_to_price: dict[int, float] = {}
        sku_to_name: dict[int, str] = {}

        for ds in nearby_stores:
            for product in ds.get_all_products():
                sku = product.sku
                if sku not in sku_to_price:
                    sku_to_price[sku] = product.price
                    sku_to_name[sku] = product.name

        for sku, price in sku_to_price.items():
            print(f"  SKU {sku} - {sku_to_name[sku]} @ ₹{price}")

    @staticmethod
    def initialize() -> None:
        ds_manager = DarkStoreManager.get_instance()

        # DarkStore A.......
        dark_store_a = DarkStore("DarkStoreA", 0.0, 0.0)
        dark_store_a.set_replenish_strategy(ThresholdReplenishStrategy(3))
        print("\nAdding stocks in DarkStoreA....")
        dark_store_a.add_stock(101, 5)
        dark_store_a.add_stock(102, 2)

        # DarkStore B.......
        dark_store_b = DarkStore("DarkStoreB", 4.0, 1.0)
        dark_store_b.set_replenish_strategy(ThresholdReplenishStrategy(3))
        print("\nAdding stocks in DarkStoreB....")
        dark_store_b.add_stock(101, 3)
        dark_store_b.add_stock(103, 10)

        # DarkStore C.......
        dark_store_c = DarkStore("DarkStoreC", 2.0, 3.0)
        dark_store_c.set_replenish_strategy(ThresholdReplenishStrategy(3))
        print("\nAdding stocks in DarkStoreC....")
        dark_store_c.add_stock(102, 5)
        dark_store_c.add_stock(201, 7)

        ds_manager.register_dark_store(dark_store_a)
        ds_manager.register_dark_store(dark_store_b)
        ds_manager.register_dark_store(dark_store_c)


# Main Execution
def main():
    # 1) Initialize.
    ZeptoHelper.initialize()

    # 2) A User comes on Platform
    user = User("Aditya", 1.0, 1.0)
    print(f"\nUser with name {user.name} comes on platform")

    # 3) Show all available items via Zepto
    ZeptoHelper.show_all_items(user)

    # 4) User adds items to cart
    print("\nAdding items to cart")
    cart = user.cart
    cart.add_item(101, 4)
    cart.add_item(102, 3)
    cart.add_item(103, 2)

    # 5) Place Order
    OrderManager.get_instance().place_order(user, cart)

    print("\n=== Demo Complete ===")


if __name__ == "__main__":
    main()
