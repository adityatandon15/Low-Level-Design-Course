"""
Static Polymorphism (Compile-time polymorphism) in real life says that
the same action can behave differently depending on the input parameters.
For example, a Manual car can accelerate by a fixed amount or by a
specific amount you request. In programming, we achieve this via method
overloading: multiple methods with the same name but different signatures.

Note: Python does not support method overloading. If a class defines two methods
with the same name, the second one simply replaces the first. We get the same
effect with a single method that has a default argument.
"""


class ManualCar:

    def __init__(self, brand: str, model: str):
        self.__brand = brand
        self.__model = model
        self.__is_engine_on = False
        self.__current_speed = 0
        self.__current_gear = 0

    def start_engine(self) -> None:
        self.__is_engine_on = True
        print(f"{self.__brand} {self.__model} : Engine started.")

    def stop_engine(self) -> None:
        self.__is_engine_on = False
        self.__current_speed = 0
        print(f"{self.__brand} {self.__model} : Engine turned off.")

    # Overloading accelerate - Static Polymorphism
    # accelerate()      -> increases the speed by a fixed 20 km/h
    # accelerate(speed) -> increases the speed by the requested amount
    def accelerate(self, speed: int = 20) -> None:
        if not self.__is_engine_on:
            print(f"{self.__brand} {self.__model} : Cannot accelerate! Engine is off.")
            return
        self.__current_speed += speed
        print(f"{self.__brand} {self.__model} : Accelerating to {self.__current_speed} km/h")

    def brake(self) -> None:
        self.__current_speed -= 20
        if self.__current_speed < 0:
            self.__current_speed = 0
        print(f"{self.__brand} {self.__model} : Braking! Speed is now {self.__current_speed} km/h")

    def shift_gear(self, gear: int) -> None:
        self.__current_gear = gear
        print(f"{self.__brand} {self.__model} : Shifted to gear {self.__current_gear}")


# Main Execution
def main():
    my_manual_car = ManualCar("Suzuki", "WagonR")
    my_manual_car.start_engine()
    my_manual_car.accelerate()
    my_manual_car.accelerate(40)
    my_manual_car.brake()
    my_manual_car.stop_engine()


if __name__ == "__main__":
    main()
