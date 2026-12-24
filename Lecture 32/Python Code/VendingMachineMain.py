from abc import ABC, abstractmethod


# Abstract State Interface
class VendingState(ABC):

    @abstractmethod
    def insert_coin(self, machine: "VendingMachine", coin: int) -> "VendingState":
        pass

    @abstractmethod
    def select_item(self, machine: "VendingMachine") -> "VendingState":
        pass

    @abstractmethod
    def dispense(self, machine: "VendingMachine") -> "VendingState":
        pass

    @abstractmethod
    def return_coin(self, machine: "VendingMachine") -> "VendingState":
        pass

    @abstractmethod
    def refill(self, machine: "VendingMachine", quantity: int) -> "VendingState":
        pass

    @abstractmethod
    def get_state_name(self) -> str:
        pass


# Context Class - Vending Machine
class VendingMachine:

    def __init__(self, item_count: int, item_price: int):
        self.__item_count = item_count
        self.__item_price = item_price
        self.__inserted_coins = 0

        # Create state objects
        self.__no_coin_state: VendingState = NoCoinState()
        self.__has_coin_state: VendingState = HasCoinState()
        self.__dispense_state: VendingState = DispenseState()
        self.__sold_out_state: VendingState = SoldOutState()

        # Set initial state
        if item_count > 0:
            self.__current_state = self.__no_coin_state
        else:
            self.__current_state = self.__sold_out_state

    # Delegate to current state and update state based on return value
    def insert_coin(self, coin: int) -> None:
        self.__current_state = self.__current_state.insert_coin(self, coin)

    def select_item(self) -> None:
        self.__current_state = self.__current_state.select_item(self)

    def dispense(self) -> None:
        self.__current_state = self.__current_state.dispense(self)

    def return_coin(self) -> None:
        self.__current_state = self.__current_state.return_coin(self)

    def refill(self, quantity: int) -> None:
        self.__current_state = self.__current_state.refill(self, quantity)

    # Print the status of Vending Machine
    def print_status(self) -> None:
        print("\n--- Vending Machine Status ---")
        print(f"Items remaining: {self.__item_count}")
        print(f"Inserted coin: Rs {self.__inserted_coins}")
        print(f"Current state: {self.__current_state.get_state_name()}\n")

    # Getters for states
    @property
    def no_coin_state(self) -> VendingState:
        return self.__no_coin_state

    @property
    def has_coin_state(self) -> VendingState:
        return self.__has_coin_state

    @property
    def dispense_state(self) -> VendingState:
        return self.__dispense_state

    @property
    def sold_out_state(self) -> VendingState:
        return self.__sold_out_state

    # Data access methods
    @property
    def item_count(self) -> int:
        return self.__item_count

    def decrement_item_count(self) -> None:
        self.__item_count -= 1

    def increment_item_count(self, count: int = 1) -> None:
        self.__item_count += count

    @property
    def inserted_coin(self) -> int:
        return self.__inserted_coins

    @inserted_coin.setter
    def inserted_coin(self, coin: int) -> None:
        self.__inserted_coins = coin

    def add_coin(self, coin: int) -> None:
        self.__inserted_coins += coin

    @property
    def price(self) -> int:
        return self.__item_price

    @price.setter
    def price(self, item_price: int) -> None:
        self.__item_price = item_price


# Concrete State: No Coin Inserted
class NoCoinState(VendingState):

    def insert_coin(self, machine: VendingMachine, coin: int) -> VendingState:
        machine.inserted_coin = coin  # Rs 10
        print(f"Coin inserted. Current balance: Rs {coin}")
        return machine.has_coin_state  # Transition to HasCoinState

    def select_item(self, machine: VendingMachine) -> VendingState:
        print("Please insert coin first!")
        return machine.no_coin_state  # Stay in same state

    def dispense(self, machine: VendingMachine) -> VendingState:
        print("Please insert coin and select item first!")
        return machine.no_coin_state  # Stay in same state

    def return_coin(self, machine: VendingMachine) -> VendingState:
        print("No coin to return!")
        return machine.no_coin_state  # Stay in same state

    def refill(self, machine: VendingMachine, quantity: int) -> VendingState:
        print("Items refilling")
        machine.increment_item_count(quantity)
        return machine.no_coin_state  # Stay in same state

    def get_state_name(self) -> str:
        return "NO_COIN"


# Concrete State: Coin Inserted
class HasCoinState(VendingState):

    def insert_coin(self, machine: VendingMachine, coin: int) -> VendingState:
        machine.add_coin(coin)
        print(f"Additional coin inserted. Current balance: Rs {machine.inserted_coin}")
        return machine.has_coin_state  # Stay in same state

    def select_item(self, machine: VendingMachine) -> VendingState:
        if machine.inserted_coin >= machine.price:
            print("Item selected. Dispensing...")

            change = machine.inserted_coin - machine.price
            if change > 0:
                print(f"Change returned: Rs {change}")
            machine.inserted_coin = 0

            return machine.dispense_state  # Transition to DispenseState
        else:
            needed = machine.price - machine.inserted_coin
            print(f"Insufficient funds. Need Rs {needed} more.")
            return machine.has_coin_state  # Stay in same state

    def dispense(self, machine: VendingMachine) -> VendingState:
        print("Please select an item first!")
        return machine.has_coin_state  # Stay in same state

    def return_coin(self, machine: VendingMachine) -> VendingState:
        print(f"Coin returned: Rs {machine.inserted_coin}")
        machine.inserted_coin = 0
        return machine.no_coin_state  # Transition to NoCoinState

    def refill(self, machine: VendingMachine, quantity: int) -> VendingState:
        print("Can't refil in this state")
        return machine.has_coin_state  # Stay in same state

    def get_state_name(self) -> str:
        return "HAS_COIN"


# Concrete State: Item Sold
class DispenseState(VendingState):

    def insert_coin(self, machine: VendingMachine, coin: int) -> VendingState:
        print(f"Please wait, already dispensing item. Coin returned: Rs {coin}")
        return machine.dispense_state  # Stay in same state

    def select_item(self, machine: VendingMachine) -> VendingState:
        print("Already dispensing item. Please wait.")
        return machine.dispense_state  # Stay in same state

    def dispense(self, machine: VendingMachine) -> VendingState:
        print("Item dispensed!")
        machine.decrement_item_count()

        if machine.item_count > 0:
            return machine.no_coin_state  # Transition to NoCoinState
        else:
            print("Machine is now sold out!")
            return machine.sold_out_state  # Transition to SoldOutState

    def return_coin(self, machine: VendingMachine) -> VendingState:
        print("Cannot return coin while dispensing item!")
        return machine.dispense_state  # Stay in same state

    def refill(self, machine: VendingMachine, quantity: int) -> VendingState:
        print("Can't refil in this state")
        return machine.dispense_state  # Stay in same state

    def get_state_name(self) -> str:
        return "DISPENSING"


# Concrete State: Sold Out
class SoldOutState(VendingState):

    def insert_coin(self, machine: VendingMachine, coin: int) -> VendingState:
        print(f"Machine is sold out. Coin returned: Rs {coin}")
        return machine.sold_out_state  # Stay in same state

    def select_item(self, machine: VendingMachine) -> VendingState:
        print("Machine is sold out!")
        return machine.sold_out_state  # Stay in same state

    def dispense(self, machine: VendingMachine) -> VendingState:
        print("Machine is sold out!")
        return machine.sold_out_state  # Stay in same state

    def return_coin(self, machine: VendingMachine) -> VendingState:
        print("Machine is sold out. No coin inserted.")
        return machine.sold_out_state  # Stay in same state

    def refill(self, machine: VendingMachine, quantity: int) -> VendingState:
        print("Items refilling")
        machine.increment_item_count(quantity)
        return machine.no_coin_state  # Transition to NoCoinState

    def get_state_name(self) -> str:
        return "SOLD_OUT"


# Main Execution
def main():
    print("=== Water Bottle VENDING MACHINE ===")

    item_count = 2
    item_price = 20

    machine = VendingMachine(item_count, item_price)
    machine.print_status()

    # Test scenarios - each operation potentially changes state
    print("1. Trying to select item without coin:")
    machine.select_item()  # Should ask for coin, no state change
    machine.print_status()

    print("2. Inserting coin:")
    machine.insert_coin(10)  # State changes to HAS_COIN
    machine.print_status()

    print("3. Selecting item with insufficient funds:")
    machine.select_item()  # Insufficient funds, stays in HAS_COIN
    machine.print_status()

    print("4. Adding more coins:")
    machine.insert_coin(10)  # Add more money, stays in HAS_COIN
    machine.print_status()

    print("5. Selecting item Now")
    machine.select_item()  # State changes to DISPENSING
    machine.print_status()

    print("6. Dispensing item:")
    machine.dispense()  # State changes to NO_COIN (items remaining)
    machine.print_status()

    print("7. Buying last item:")
    machine.insert_coin(20)  # State changes to HAS_COIN
    machine.select_item()  # State changes to DISPENSING
    machine.dispense()  # State changes to SOLD_OUT (no items left)
    machine.print_status()

    print("8. Trying to use sold out machine:")
    machine.insert_coin(5)  # Coin returned, stays in SOLD_OUT

    print("9. Trying to use sold out machine:")
    machine.refill(2)
    machine.print_status()  # State changes NO_COIN


if __name__ == "__main__":
    main()
