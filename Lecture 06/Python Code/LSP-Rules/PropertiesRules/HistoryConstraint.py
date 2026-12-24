# Subclass methods should not be allowed state changes that
# the base class never allowed.


class BankAccount:

    def __init__(self, b: float):
        if b < 0:
            raise ValueError("Balance can't be negative")
        self._balance = b

    # History Constraint: withdraw should be allowed
    def withdraw(self, amount: float) -> None:
        if self._balance - amount < 0:
            raise RuntimeError("Insufficient funds")
        self._balance -= amount
        print(f"Amount withdrawn. Remaining balance is {self._balance}")


class FixedDepositAccount(BankAccount):

    def __init__(self, b: float):
        super().__init__(b)

    # LSP break! History constraint broken!
    # Parent class behavior changed: Now withdraw is not allowed.
    # This class will break client code that relies on withdraw.
    def withdraw(self, amount: float) -> None:
        raise RuntimeError("Withdraw not allowed in Fixed Deposit")


# Main Execution
def main():
    bank_account = BankAccount(100.0)
    bank_account.withdraw(100.0)


if __name__ == "__main__":
    main()
