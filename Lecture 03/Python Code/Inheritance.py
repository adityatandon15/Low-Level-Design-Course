"""
We know that real world Objects show inheritance relationship where we
have parent object and child object. child object have all the characters
or behaviours that parent have plus some additional characters/behaviours.
Like all cars in real world have a brand, model etc and can start, stop,
accelerate etc. But some specific cars like manual car have gear System
while other specific cars like Electric cars have battery system.

We represent this scenario of real world in programming by creating a parent class and
defining all the characters(variables) or behaviours(methods) that all cars
have in parent class. Then we create different child classes that inherits
from this parent class and define only those characters and behaviours
that are specific to them. Although objects of these child classes can
access or call parent class characters(variables) and behaviours(methods).
Hence providing code reusability.
"""


class Car:

    def __init__(self, brand: str, model: str):
        # Protected members (prefixed with _) are meant for this class and its child classes.
        self._brand = brand
        self._model = model
        self._is_engine_on = False
        self._current_speed = 0

    # Common methods for all cars
    def start_engine(self) -> None:
        self._is_engine_on = True
        print(f"{self._brand} {self._model} : Engine started.")

    def stop_engine(self) -> None:
        self._is_engine_on = False
        self._current_speed = 0
        print(f"{self._brand} {self._model} : Engine turned off.")

    def accelerate(self) -> None:
        if not self._is_engine_on:
            print(f"{self._brand} {self._model} : Cannot accelerate! Engine is off.")
            return
        self._current_speed += 20
        print(f"{self._brand} {self._model} : Accelerating to {self._current_speed} km/h")

    def brake(self) -> None:
        self._current_speed -= 20
        if self._current_speed < 0:
            self._current_speed = 0
        print(f"{self._brand} {self._model} : Braking! Speed is now {self._current_speed} km/h")


# Inherits from Car
class ManualCar(Car):

    def __init__(self, brand: str, model: str):
        super().__init__(brand, model)
        self.__current_gear = 0  # Specific to Manual Car.

    # Specialized method for Manual Car
    def shift_gear(self, gear: int) -> None:
        self.__current_gear = gear
        print(f"{self._brand} {self._model} : Shifted to gear {self.__current_gear}")


# Inherits from Car
class ElectricCar(Car):

    def __init__(self, brand: str, model: str):
        super().__init__(brand, model)
        self.__battery_level = 100  # Specific to Electric Car.

    # Specialized method for Electric Car
    def charge_battery(self) -> None:
        self.__battery_level = 100
        print(f"{self._brand} {self._model} : Battery fully charged!")


# Main Execution
def main():
    my_manual_car = ManualCar("Suzuki", "WagonR")
    my_manual_car.start_engine()
    my_manual_car.shift_gear(1)  # Specific to Manual Car
    my_manual_car.accelerate()
    my_manual_car.brake()
    my_manual_car.stop_engine()

    print("----------------------")

    my_electric_car = ElectricCar("Tesla", "Model S")
    my_electric_car.charge_battery()  # Specific to Electric Car
    my_electric_car.start_engine()
    my_electric_car.accelerate()
    my_electric_car.brake()
    my_electric_car.stop_engine()


if __name__ == "__main__":
    main()
