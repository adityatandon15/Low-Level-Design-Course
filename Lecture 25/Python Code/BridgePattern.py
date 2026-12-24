from abc import ABC, abstractmethod


# Implementation Hierarchy: Engine interface (LLL)
class Engine(ABC):

    @abstractmethod
    def start(self) -> None:
        pass


# Concrete Implementors (LLL)
class PetrolEngine(Engine):

    def start(self) -> None:
        print("Petrol engine starting with ignition!")


class DieselEngine(Engine):

    def start(self) -> None:
        print("Diesel engine roaring to life!")


class ElectricEngine(Engine):

    def start(self) -> None:
        print("Electric engine powering up silently!")


# Abstraction Hierarchy: Car (HLL)
class Car(ABC):

    def __init__(self, e: Engine):
        self._engine = e

    @abstractmethod
    def drive(self) -> None:
        pass


# Refined Abstraction: Sedan
class Sedan(Car):

    def __init__(self, e: Engine):
        super().__init__(e)

    def drive(self) -> None:
        self._engine.start()
        print("Driving a Sedan on the highway.")


# Refined Abstraction: SUV
class SUV(Car):

    def __init__(self, e: Engine):
        super().__init__(e)

    def drive(self) -> None:
        self._engine.start()
        print("Driving an SUV off-road.")


# Main Execution
def main():
    # Create Engine implementations
    petrol_eng: Engine = PetrolEngine()
    diesel_eng: Engine = DieselEngine()
    electric_eng: Engine = ElectricEngine()

    # Create Car abstractions, injecting Engine implementations
    my_sedan: Car = Sedan(petrol_eng)
    my_suv: Car = SUV(electric_eng)
    your_suv: Car = SUV(diesel_eng)

    # Use the cars
    my_sedan.drive()  # Petrol engine + Sedan
    my_suv.drive()  # Electric engine + SUV
    your_suv.drive()  # Diesel engine + SUV


if __name__ == "__main__":
    main()
