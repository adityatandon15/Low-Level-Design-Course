import threading
from abc import ABC, abstractmethod
from enum import Enum, auto


# ----------------------------
# Discount Strategy (Strategy Pattern)
# ----------------------------
class DiscountStrategy(ABC):

    @abstractmethod
    def calculate(self, base_amount: float) -> float:
        pass


class FlatDiscountStrategy(DiscountStrategy):

    def __init__(self, amt: float):
        self.__amount = amt

    def calculate(self, base_amount: float) -> float:
        return min(self.__amount, base_amount)


class PercentageDiscountStrategy(DiscountStrategy):

    def __init__(self, pct: float):
        self.__percent = pct

    def calculate(self, base_amount: float) -> float:
        return (self.__percent / 100.0) * base_amount


class PercentageWithCapStrategy(DiscountStrategy):

    def __init__(self, pct: float, cap_val: float):
        self.__percent = pct
        self.__cap = cap_val

    def calculate(self, base_amount: float) -> float:
        disc = (self.__percent / 100.0) * base_amount
        return self.__cap if disc > self.__cap else disc


class StrategyType(Enum):
    FLAT = auto()
    PERCENT = auto()
    PERCENT_WITH_CAP = auto()


# ----------------------------
# DiscountStrategyManager (Singleton)
# ----------------------------
class DiscountStrategyManager:
    _instance: "DiscountStrategyManager | None" = None
    _lock = threading.Lock()

    @classmethod
    def get_instance(cls) -> "DiscountStrategyManager":
        with cls._lock:
            if cls._instance is None:
                cls._instance = cls()
            return cls._instance

    def get_strategy(self, type: StrategyType, param1: float, param2: float) -> DiscountStrategy | None:
        if type == StrategyType.FLAT:
            return FlatDiscountStrategy(param1)
        elif type == StrategyType.PERCENT:
            return PercentageDiscountStrategy(param1)
        elif type == StrategyType.PERCENT_WITH_CAP:
            return PercentageWithCapStrategy(param1, param2)
        else:
            return None


# ----------------------------
# Assume existing Cart and Product classes
# ----------------------------
class Product:

    def __init__(self, name: str, category: str, price: float):
        self.__name = name
        self.__category = category
        self.__price = price

    @property
    def name(self) -> str:
        return self.__name

    @property
    def category(self) -> str:
        return self.__category

    @property
    def price(self) -> float:
        return self.__price


class CartItem:

    def __init__(self, prod: Product, qty: int):
        self.__product = prod
        self.__quantity = qty

    def item_total(self) -> float:
        return self.__product.price * self.__quantity

    @property
    def product(self) -> Product:
        return self.__product


class Cart:

    def __init__(self):
        self.__items: list[CartItem] = []
        self.__original_total = 0.0
        self.__current_total = 0.0
        self.__loyalty_member = False
        self.__payment_bank = ""

    def add_product(self, prod: Product, qty: int) -> None:
        item = CartItem(prod, qty)
        self.__items.append(item)
        self.__original_total += item.item_total()
        self.__current_total += item.item_total()

    @property
    def original_total(self) -> float:
        return self.__original_total

    @property
    def current_total(self) -> float:
        return self.__current_total

    def apply_discount(self, d: float) -> None:
        self.__current_total -= d
        if self.__current_total < 0:
            self.__current_total = 0.0

    @property
    def loyalty_member(self) -> bool:
        return self.__loyalty_member

    @loyalty_member.setter
    def loyalty_member(self, member: bool) -> None:
        self.__loyalty_member = member

    @property
    def payment_bank(self) -> str:
        return self.__payment_bank

    @payment_bank.setter
    def payment_bank(self, bank: str) -> None:
        self.__payment_bank = bank

    @property
    def items(self) -> list[CartItem]:
        return self.__items


# ----------------------------
# Coupon base class (Chain of Responsibility)
# ----------------------------
class Coupon(ABC):

    def __init__(self):
        self.__next: "Coupon | None" = None

    @property
    def next(self) -> "Coupon | None":
        return self.__next

    @next.setter
    def next(self, nxt: "Coupon") -> None:
        self.__next = nxt

    def apply_discount(self, cart: Cart) -> None:
        if self.is_applicable(cart):
            discount = self.get_discount(cart)
            cart.apply_discount(discount)
            print(f"{self.name()} applied: {discount}")
            if not self.is_combinable():
                return
        if self.__next is not None:
            self.__next.apply_discount(cart)

    @abstractmethod
    def is_applicable(self, cart: Cart) -> bool:
        pass

    @abstractmethod
    def get_discount(self, cart: Cart) -> float:
        pass

    def is_combinable(self) -> bool:
        return True

    @abstractmethod
    def name(self) -> str:
        pass


# ----------------------------
# Concrete Coupons
# ----------------------------
class SeasonalOffer(Coupon):

    def __init__(self, pct: float, cat: str):
        super().__init__()
        self.__percent = pct
        self.__category = cat
        self.__strat = DiscountStrategyManager.get_instance().get_strategy(
            StrategyType.PERCENT, self.__percent, 0.0
        )

    def is_applicable(self, cart: Cart) -> bool:
        for item in cart.items:
            if item.product.category == self.__category:
                return True
        return False

    def get_discount(self, cart: Cart) -> float:
        subtotal = 0.0
        for item in cart.items:
            if item.product.category == self.__category:
                subtotal += item.item_total()
        return self.__strat.calculate(subtotal)

    def name(self) -> str:
        return f"Seasonal Offer {int(self.__percent)}% off {self.__category}"


class LoyaltyDiscount(Coupon):

    def __init__(self, pct: float):
        super().__init__()
        self.__percent = pct
        self.__strat = DiscountStrategyManager.get_instance().get_strategy(
            StrategyType.PERCENT, self.__percent, 0.0
        )

    def is_applicable(self, cart: Cart) -> bool:
        return cart.loyalty_member

    def get_discount(self, cart: Cart) -> float:
        return self.__strat.calculate(cart.current_total)

    def name(self) -> str:
        return f"Loyalty Discount {int(self.__percent)}% off"


class BulkPurchaseDiscount(Coupon):

    def __init__(self, thr: float, off: float):
        super().__init__()
        self.__threshold = thr
        self.__flat_off = off
        self.__strat = DiscountStrategyManager.get_instance().get_strategy(
            StrategyType.FLAT, self.__flat_off, 0.0
        )

    def is_applicable(self, cart: Cart) -> bool:
        return cart.original_total >= self.__threshold

    def get_discount(self, cart: Cart) -> float:
        return self.__strat.calculate(cart.current_total)

    def name(self) -> str:
        return f"Bulk Purchase Rs {int(self.__flat_off)} off over {int(self.__threshold)}"


class BankingCoupon(Coupon):

    def __init__(self, b: str, ms: float, percent: float, off_cap: float):
        super().__init__()
        self.__bank = b
        self.__min_spend = ms
        self.__percent = percent
        self.__off_cap = off_cap
        self.__strat = DiscountStrategyManager.get_instance().get_strategy(
            StrategyType.PERCENT_WITH_CAP, percent, off_cap
        )

    def is_applicable(self, cart: Cart) -> bool:
        return cart.payment_bank == self.__bank and cart.original_total >= self.__min_spend

    def get_discount(self, cart: Cart) -> float:
        return self.__strat.calculate(cart.current_total)

    def name(self) -> str:
        return f"{self.__bank} Bank Rs {int(self.__percent)} off upto {int(self.__off_cap)}"


# ----------------------------
# CouponManager (Singleton)
# ----------------------------
class CouponManager:
    _instance: "CouponManager | None" = None
    _instance_lock = threading.Lock()

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__head: Coupon | None = None
        self.__lock = threading.RLock()

    @classmethod
    def get_instance(cls) -> "CouponManager":
        with cls._instance_lock:
            if cls._instance is None:
                cls._instance = cls()
            return cls._instance

    def register_coupon(self, coupon: Coupon) -> None:
        with self.__lock:
            if self.__head is None:
                self.__head = coupon
            else:
                cur = self.__head
                while cur.next is not None:
                    cur = cur.next
                cur.next = coupon

    def get_applicable(self, cart: Cart) -> list[str]:
        with self.__lock:
            res: list[str] = []
            cur = self.__head
            while cur is not None:
                if cur.is_applicable(cart):
                    res.append(cur.name())
                cur = cur.next
            return res

    def apply_all(self, cart: Cart) -> float:
        with self.__lock:
            if self.__head is not None:
                self.__head.apply_discount(cart)
            return cart.current_total


# ----------------------------
# Main: Client code
# ----------------------------
def main():
    mgr = CouponManager.get_instance()
    mgr.register_coupon(SeasonalOffer(10.0, "Clothing"))
    mgr.register_coupon(LoyaltyDiscount(5.0))
    mgr.register_coupon(BulkPurchaseDiscount(1000.0, 100.0))
    mgr.register_coupon(BankingCoupon("ABC", 2000.0, 15.0, 500.0))

    p1 = Product("Winter Jacket", "Clothing", 1000.0)
    p2 = Product("Smartphone", "Electronics", 20000.0)
    p3 = Product("Jeans", "Clothing", 1000.0)
    p4 = Product("Headphones", "Electronics", 2000.0)

    cart = Cart()
    cart.add_product(p1, 1)
    cart.add_product(p2, 1)
    cart.add_product(p3, 2)
    cart.add_product(p4, 1)
    cart.loyalty_member = True
    cart.payment_bank = "ABC"

    print(f"Original Cart Total: {cart.original_total} Rs")

    applicable = mgr.get_applicable(cart)
    print("Applicable Coupons:")
    for name in applicable:
        print(f" - {name}")

    final_total = mgr.apply_all(cart)
    print(f"Final Cart Total after discounts: {final_total} Rs")


if __name__ == "__main__":
    main()
