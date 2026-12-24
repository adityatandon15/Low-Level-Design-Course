from strategies.PaymentStrategy import PaymentStrategy


class CreditCardPaymentStrategy(PaymentStrategy):

    def __init__(self, card: str):
        self.__card_number = card

    def pay(self, amount: float) -> None:
        print(f"Paid ₹{amount} using Credit Card ({self.__card_number})")
