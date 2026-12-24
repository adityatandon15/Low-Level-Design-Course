# Class Invariant of a parent class Object should not be broken by child class Object.
# Hence child class can either maintain or strengthen the invariant but never narrows it down.


# Invariant: Balance cannot be negative
class BankAccount:

    def __init__(self, b: float):
        if b < 0:
            raise ValueError("Balance can't be negative")
        self._balance = b

    def withdraw(self, amount: float) -> None:
        if self._balance - amount < 0:
            raise RuntimeError("Insufficient funds")
        self._balance -= amount
        print(f"Amount withdrawn. Remaining balance is {self._balance}")


# Breaks invariant: Should not be allowed.
class CheatAccount(BankAccount):

    def __init__(self, b: float):
        super().__init__(b)

    def withdraw(self, amount: float) -> None:
        self._balance -= amount  # LSP break! Negative balance allowed
        print(f"Amount withdrawn. Remaining balance is {self._balance}")


# Main Execution
def main():
    bank_account = BankAccount(100.0)
    bank_account.withdraw(100.0)


if __name__ == "__main__":
    main()
