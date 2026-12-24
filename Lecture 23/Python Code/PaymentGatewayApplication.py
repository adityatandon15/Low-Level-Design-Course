import random
from abc import ABC, abstractmethod
from enum import Enum, auto


# ----------------------------
# Data structure for payment details
# ----------------------------
class PaymentRequest:

    def __init__(self, sender: str, receiver: str, amt: float, curr: str):
        self.sender = sender
        self.receiver = receiver
        self.amount = amt
        self.currency = curr


# ----------------------------
# Banking System interface and implementations (Strategy for actual payment logic)
# ----------------------------
class BankingSystem(ABC):

    @abstractmethod
    def process_payment(self, amount: float) -> bool:
        pass


class PaytmBankingSystem(BankingSystem):

    def process_payment(self, amount: float) -> bool:
        # Simulate 80% success
        r = random.randrange(100)
        return r < 80


class RazorpayBankingSystem(BankingSystem):

    def process_payment(self, amount: float) -> bool:
        print(f"[BankingSystem-Razorpay] Processing payment of {amount}...")
        # Simulate 90% success
        r = random.randrange(100)
        return r < 90


# ----------------------------
# Abstract base class for Payment Gateway (Template Method Pattern)
# ----------------------------
class PaymentGateway(ABC):

    def __init__(self):
        self._banking_system: BankingSystem | None = None

    # Template method defining the standard payment flow
    def process_payment(self, request: PaymentRequest) -> bool:
        if not self._validate_payment(request):
            print(f"[PaymentGateway] Validation failed for {request.sender}.")
            return False
        if not self._initiate_payment(request):
            print(f"[PaymentGateway] Initiation failed for {request.sender}.")
            return False
        if not self._confirm_payment(request):
            print(f"[PaymentGateway] Confirmation failed for {request.sender}.")
            return False
        return True

    # Steps to be implemented by concrete gateways
    @abstractmethod
    def _validate_payment(self, request: PaymentRequest) -> bool:
        pass

    @abstractmethod
    def _initiate_payment(self, request: PaymentRequest) -> bool:
        pass

    @abstractmethod
    def _confirm_payment(self, request: PaymentRequest) -> bool:
        pass


# ----------------------------
# Concrete Payment Gateway for Paytm
# ----------------------------
class PaytmGateway(PaymentGateway):

    def __init__(self):
        super().__init__()
        self._banking_system = PaytmBankingSystem()

    def _validate_payment(self, request: PaymentRequest) -> bool:
        print(f"[Paytm] Validating payment for {request.sender}.")
        if request.amount <= 0 or request.currency != "INR":
            return False
        return True

    def _initiate_payment(self, request: PaymentRequest) -> bool:
        print(f"[Paytm] Initiating payment of {request.amount} {request.currency} for {request.sender}.")
        return self._banking_system.process_payment(request.amount)

    def _confirm_payment(self, request: PaymentRequest) -> bool:
        print(f"[Paytm] Confirming payment for {request.sender}.")
        # Confirmation always succeeds in this simulation
        return True


# ----------------------------
# Concrete Payment Gateway for Razorpay
# ----------------------------
class RazorpayGateway(PaymentGateway):

    def __init__(self):
        super().__init__()
        self._banking_system = RazorpayBankingSystem()

    def _validate_payment(self, request: PaymentRequest) -> bool:
        print(f"[Razorpay] Validating payment for {request.sender}.")
        if request.amount <= 0:
            return False
        return True

    def _initiate_payment(self, request: PaymentRequest) -> bool:
        print(f"[Razorpay] Initiating payment of {request.amount} {request.currency} for {request.sender}.")
        return self._banking_system.process_payment(request.amount)

    def _confirm_payment(self, request: PaymentRequest) -> bool:
        print(f"[Razorpay] Confirming payment for {request.sender}.")
        # Confirmation always succeeds in this simulation
        return True


# ----------------------------
# Proxy class that wraps a PaymentGateway to add retries (Proxy Pattern)
# ----------------------------
class PaymentGatewayProxy(PaymentGateway):

    def __init__(self, gateway: PaymentGateway, max_retries: int):
        super().__init__()
        self.__real_gateway = gateway
        self.__retries = max_retries

    def process_payment(self, request: PaymentRequest) -> bool:
        result = False
        for attempt in range(self.__retries):
            if attempt > 0:
                print(f"[Proxy] Retrying payment (attempt {attempt + 1}) for {request.sender}.")
            result = self.__real_gateway.process_payment(request)
            if result:
                break
        if not result:
            print(f"[Proxy] Payment failed after {self.__retries} attempts for {request.sender}.")
        return result

    def _validate_payment(self, request: PaymentRequest) -> bool:
        return self.__real_gateway._validate_payment(request)

    def _initiate_payment(self, request: PaymentRequest) -> bool:
        return self.__real_gateway._initiate_payment(request)

    def _confirm_payment(self, request: PaymentRequest) -> bool:
        return self.__real_gateway._confirm_payment(request)


# ----------------------------
# Gateway Factory for creating gateway (Singleton)
# ----------------------------
class GatewayType(Enum):
    PAYTM = auto()
    RAZORPAY = auto()


class GatewayFactory:
    _instance: "GatewayFactory"

    @classmethod
    def get_instance(cls) -> "GatewayFactory":
        return cls._instance

    def get_gateway(self, type: GatewayType) -> PaymentGateway:
        if type == GatewayType.PAYTM:
            payment_gateway: PaymentGateway = PaytmGateway()
            return PaymentGatewayProxy(payment_gateway, 3)
        else:
            payment_gateway = RazorpayGateway()
            return PaymentGatewayProxy(payment_gateway, 1)


# Eager initialization of the singleton
GatewayFactory._instance = GatewayFactory()


# ----------------------------
# Unified API service (Singleton)
# ----------------------------
class PaymentService:
    _instance: "PaymentService"

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__gateway: PaymentGateway | None = None

    @classmethod
    def get_instance(cls) -> "PaymentService":
        return cls._instance

    def set_gateway(self, g: PaymentGateway) -> None:
        self.__gateway = g

    def process_payment(self, request: PaymentRequest) -> bool:
        if self.__gateway is None:
            print("[PaymentService] No payment gateway selected.")
            return False
        return self.__gateway.process_payment(request)


# Eager initialization of the singleton
PaymentService._instance = PaymentService()


# ----------------------------
# Controller class for all client requests (Singleton)
# ----------------------------
class PaymentController:
    _instance: "PaymentController"

    @classmethod
    def get_instance(cls) -> "PaymentController":
        return cls._instance

    def handle_payment(self, type: GatewayType, req: PaymentRequest) -> bool:
        payment_gateway = GatewayFactory.get_instance().get_gateway(type)
        PaymentService.get_instance().set_gateway(payment_gateway)
        return PaymentService.get_instance().process_payment(req)


# Eager initialization of the singleton
PaymentController._instance = PaymentController()


# ----------------------------
# Main: Client code now goes through controller
# ----------------------------
def main():
    req1 = PaymentRequest("Aditya", "Shubham", 1000.0, "INR")

    print("Processing via Paytm")
    print("------------------------------")
    res1 = PaymentController.get_instance().handle_payment(GatewayType.PAYTM, req1)
    print(f"Result: {'SUCCESS' if res1 else 'FAIL'}")
    print("------------------------------\n")

    req2 = PaymentRequest("Shubham", "Aditya", 500.0, "USD")

    print("Processing via Razorpay")
    print("------------------------------")
    res2 = PaymentController.get_instance().handle_payment(GatewayType.RAZORPAY, req2)
    print(f"Result: {'SUCCESS' if res2 else 'FAIL'}")
    print("------------------------------")


if __name__ == "__main__":
    main()
