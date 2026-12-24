from abc import ABC, abstractmethod


class MoneyHandler(ABC):

    def __init__(self):
        self._next_handler: "MoneyHandler | None" = None

    def set_next_handler(self, next: "MoneyHandler") -> None:
        self._next_handler = next

    @abstractmethod
    def dispense(self, amount: int) -> None:
        pass


class ThousandHandler(MoneyHandler):

    def __init__(self, num_notes: int):
        super().__init__()
        self.__num_notes = num_notes

    def dispense(self, amount: int) -> None:
        notes_needed = amount // 1000

        if notes_needed > self.__num_notes:
            notes_needed = self.__num_notes
            self.__num_notes = 0
        else:
            self.__num_notes -= notes_needed

        if notes_needed > 0:
            print(f"Dispensing {notes_needed} x ₹1000 notes.")

        remaining_amount = amount - (notes_needed * 1000)
        if remaining_amount > 0:
            if self._next_handler is not None:
                self._next_handler.dispense(remaining_amount)
            else:
                print(f"Remaining amount of {remaining_amount} cannot be fulfilled (Insufficinet fund in ATM)")


class FiveHundredHandler(MoneyHandler):

    def __init__(self, num_notes: int):
        super().__init__()
        self.__num_notes = num_notes

    def dispense(self, amount: int) -> None:
        notes_needed = amount // 500

        if notes_needed > self.__num_notes:
            notes_needed = self.__num_notes
            self.__num_notes = 0
        else:
            self.__num_notes -= notes_needed

        if notes_needed > 0:
            print(f"Dispensing {notes_needed} x ₹500 notes.")

        remaining_amount = amount - (notes_needed * 500)
        if remaining_amount > 0:
            if self._next_handler is not None:
                self._next_handler.dispense(remaining_amount)
            else:
                print(f"Remaining amount of {remaining_amount} cannot be fulfilled (Insufficinet fund in ATM)")


class TwoHundredHandler(MoneyHandler):

    def __init__(self, num_notes: int):
        super().__init__()
        self.__num_notes = num_notes

    def dispense(self, amount: int) -> None:
        notes_needed = amount // 200

        if notes_needed > self.__num_notes:
            notes_needed = self.__num_notes
            self.__num_notes = 0
        else:
            self.__num_notes -= notes_needed

        if notes_needed > 0:
            print(f"Dispensing {notes_needed} x ₹200 notes.")

        remaining_amount = amount - (notes_needed * 200)
        if remaining_amount > 0:
            if self._next_handler is not None:
                self._next_handler.dispense(remaining_amount)
            else:
                print(f"Remaining amount of {remaining_amount} cannot be fulfilled (Insufficinet fund in ATM)")


class HundredHandler(MoneyHandler):

    def __init__(self, num_notes: int):
        super().__init__()
        self.__num_notes = num_notes

    def dispense(self, amount: int) -> None:
        notes_needed = amount // 100

        if notes_needed > self.__num_notes:
            notes_needed = self.__num_notes
            self.__num_notes = 0
        else:
            self.__num_notes -= notes_needed

        if notes_needed > 0:
            print(f"Dispensing {notes_needed} x ₹100 notes.")

        remaining_amount = amount - (notes_needed * 100)
        if remaining_amount > 0:
            if self._next_handler is not None:
                self._next_handler.dispense(remaining_amount)
            else:
                print(f"Remaining amount of {remaining_amount} cannot be fulfilled (Insufficinet fund in ATM)")


# Main Execution
def main():
    thousand_handler: MoneyHandler = ThousandHandler(3)
    five_hundred_handler: MoneyHandler = FiveHundredHandler(5)
    two_hundred_handler: MoneyHandler = TwoHundredHandler(10)
    hundred_handler: MoneyHandler = HundredHandler(20)

    thousand_handler.set_next_handler(five_hundred_handler)
    five_hundred_handler.set_next_handler(two_hundred_handler)
    two_hundred_handler.set_next_handler(hundred_handler)

    amount_to_withdraw = 4000

    print(f"\nDispensing amount: ₹{amount_to_withdraw}")
    thousand_handler.dispense(amount_to_withdraw)


if __name__ == "__main__":
    main()
