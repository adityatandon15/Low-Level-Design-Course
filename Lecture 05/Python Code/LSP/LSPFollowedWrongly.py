from abc import ABC, abstractmethod


# Account interface
class Account(ABC):

    @abstractmethod
    def deposit(self, amount: float) -> None:
        pass

    @abstractmethod
    def withdraw(self, amount: float) -> None:
        pass


class SavingAccount(Account):

    def __init__(self):
        self.__balance = 0.0

    def deposit(self, amount: float) -> None:
        self.__balance += amount
        print(f"Deposited: {amount} in Savings Account. New Balance: {self.__balance}")

    def withdraw(self, amount: float) -> None:
        if self.__balance >= amount:
            self.__balance -= amount
            print(f"Withdrawn: {amount} from Savings Account. New Balance: {self.__balance}")
        else:
            print("Insufficient funds in Savings Account!")


class CurrentAccount(Account):

    def __init__(self):
        self.__balance = 0.0

    def deposit(self, amount: float) -> None:
        self.__balance += amount
        print(f"Deposited: {amount} in Current Account. New Balance: {self.__balance}")

    def withdraw(self, amount: float) -> None:
        if self.__balance >= amount:
            self.__balance -= amount
            print(f"Withdrawn: {amount} from Current Account. New Balance: {self.__balance}")
        else:
            print("Insufficient funds in Current Account!")


class FixedTermAccount(Account):

    def __init__(self):
        self.__balance = 0.0

    def deposit(self, amount: float) -> None:
        self.__balance += amount
        print(f"Deposited: {amount} in Fixed Term Account. New Balance: {self.__balance}")

    def withdraw(self, amount: float) -> None:
        raise NotImplementedError("Withdrawal not allowed in Fixed Term Account!")


class BankClient:

    def __init__(self, accounts: list[Account]):
        self.__accounts = accounts

    def process_transactions(self) -> None:
        for acc in self.__accounts:
            acc.deposit(1000.0)

            # Checking account type explicitly
            if isinstance(acc, FixedTermAccount):
                print("Skipping withdrawal for Fixed Term Account.")
            else:
                try:
                    acc.withdraw(500.0)
                except NotImplementedError as e:
                    print(f"Exception: {e}")


# Main Execution
def main():
    accounts: list[Account] = []
    accounts.append(SavingAccount())
    accounts.append(CurrentAccount())
    accounts.append(FixedTermAccount())

    client = BankClient(accounts)
    client.process_transactions()


if __name__ == "__main__":
    main()
