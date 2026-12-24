from strategies.PaymentStrategy import PaymentStrategy


class UpiPaymentStrategy(PaymentStrategy):

    def __init__(self, mob: str):
        self.__mobile = mob

    def pay(self, amount: float) -> None:
        print(f"Paid ₹{amount} using UPI ({self.__mobile})")
