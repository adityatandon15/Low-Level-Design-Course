from abc import ABC, abstractmethod


# 1. DepositOnlyAccount interface: only allows deposits
class DepositOnlyAccount(ABC):

    @abstractmethod
    def deposit(self, amount: float) -> None:
        pass


# 2. WithdrawableAccount interface: allows deposits and withdrawals
class WithdrawableAccount(DepositOnlyAccount):

    @abstractmethod
    def withdraw(self, amount: float) -> None:
        pass


class SavingAccount(WithdrawableAccount):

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


class CurrentAccount(WithdrawableAccount):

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


class FixedTermAccount(DepositOnlyAccount):

    def __init__(self):
        self.__balance = 0.0

    def deposit(self, amount: float) -> None:
        self.__balance += amount
        print(f"Deposited: {amount} in Fixed Term Account. New Balance: {self.__balance}")


class BankClient:

    def __init__(
        self,
        withdrawable_accounts: list[WithdrawableAccount],
        deposit_only_accounts: list[DepositOnlyAccount],
    ):
        self.__withdrawable_accounts = withdrawable_accounts
        self.__deposit_only_accounts = deposit_only_accounts

    def process_transactions(self) -> None:
        for acc in self.__withdrawable_accounts:
            acc.deposit(1000.0)
            acc.withdraw(500.0)
        for acc in self.__deposit_only_accounts:
            acc.deposit(5000.0)


# Main Execution
def main():
    withdrawable_accounts: list[WithdrawableAccount] = []
    withdrawable_accounts.append(SavingAccount())
    withdrawable_accounts.append(CurrentAccount())

    deposit_only_accounts: list[DepositOnlyAccount] = []
    deposit_only_accounts.append(FixedTermAccount())

    client = BankClient(withdrawable_accounts, deposit_only_accounts)
    client.process_transactions()


if __name__ == "__main__":
    main()
