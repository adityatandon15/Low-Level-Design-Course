"""
Dynamic Polymorphism in real life says that 2 Objects coming from same
family will respond to same stimulus differently. Like in real world Manual
car and Electric car will respond to accelerate() differently.

To represent this in programming, we create a parent class that defines all
characters and behaviours that are generic to all child classes and are also same in
all child classes but make those methods abstract that are generic to all
child classes but all child class will behave differently. Then those child class
will provide implementation details of these abstract methods the way they want.
"""

from abc import ABC, abstractmethod


class Car(ABC):

    def __init__(self, brand: str, model: str):
        self._brand = brand
        self._model = model
        self._is_engine_on = False
        self._current_speed = 0

    # Common methods for all cars.
    def start_engine(self) -> None:
        self._is_engine_on = True
        print(f"{self._brand} {self._model} : Engine started.")

    def stop_engine(self) -> None:
        self._is_engine_on = False
        self._current_speed = 0
        print(f"{self._brand} {self._model} : Engine turned off.")

    # Abstract methods for dynamic polymorphism
    @abstractmethod
    def accelerate(self) -> None:
        pass

    @abstractmethod
    def brake(self) -> None:
        pass


class ManualCar(Car):

    def __init__(self, brand: str, model: str):
        super().__init__(brand, model)
        self.__current_gear = 0

    # Specialized method for Manual Car
    def shift_gear(self, gear: int) -> None:
        self.__current_gear = gear
        print(f"{self._brand} {self._model} : Shifted to gear {self.__current_gear}")

    # Overriding accelerate - Dynamic Polymorphism
    def accelerate(self) -> None:
        if not self._is_engine_on:
            print(f"{self._brand} {self._model} : Cannot accelerate! Engine is off.")
            return
        self._current_speed += 20
        print(f"{self._brand} {self._model} : Accelerating to {self._current_speed} km/h")

    # Overriding brake - Dynamic Polymorphism
    def brake(self) -> None:
        self._current_speed -= 20
        if self._current_speed < 0:
            self._current_speed = 0
        print(f"{self._brand} {self._model} : Braking! Speed is now {self._current_speed} km/h")


class ElectricCar(Car):

    def __init__(self, brand: str, model: str):
        super().__init__(brand, model)
        self.__battery_level = 100

    # Specialized method for Electric Car
    def charge_battery(self) -> None:
        self.__battery_level = 100
        print(f"{self._brand} {self._model} : Battery fully charged!")

    # Overriding accelerate - Dynamic Polymorphism
    def accelerate(self) -> None:
        if not self._is_engine_on:
            print(f"{self._brand} {self._model} : Cannot accelerate! Engine is off.")
            return
        if self.__battery_level <= 0:
            print(f"{self._brand} {self._model} : Battery dead! Cannot accelerate.")
            return
        self.__battery_level -= 10
        self._current_speed += 15
        print(
            f"{self._brand} {self._model} : Accelerating to {self._current_speed} km/h. "
            f"Battery at {self.__battery_level}%."
        )

    # Overriding brake - Dynamic Polymorphism
    def brake(self) -> None:
        self._current_speed -= 15
        if self._current_speed < 0:
            self._current_speed = 0
        print(
            f"{self._brand} {self._model} : Regenerative braking! Speed is now {self._current_speed} km/h. "
            f"Battery at {self.__battery_level}%."
        )


# Main Execution
def main():
    my_manual_car: Car = ManualCar("Suzuki", "WagonR")
    my_manual_car.start_engine()
    my_manual_car.accelerate()
    my_manual_car.accelerate()
    my_manual_car.brake()
    my_manual_car.stop_engine()

    print("----------------------")

    my_electric_car: Car = ElectricCar("Tesla", "Model S")
    my_electric_car.start_engine()
    my_electric_car.accelerate()
    my_electric_car.accelerate()
    my_electric_car.brake()
    my_electric_car.stop_engine()


if __name__ == "__main__":
    main()
