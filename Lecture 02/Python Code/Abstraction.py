from abc import ABC, abstractmethod


# Car Interface -> Acts as an interface for the outside world to operate the car.
# This interface tells 'WHAT' all it can do rather than 'HOW' it does that.
# Since this is an abstract class, we cannot directly create instances of it.
class Car(ABC):

    @abstractmethod
    def start_engine(self) -> None:
        pass

    @abstractmethod
    def shift_gear(self, gear: int) -> None:
        pass

    @abstractmethod
    def accelerate(self) -> None:
        pass

    @abstractmethod
    def brake(self) -> None:
        pass

    @abstractmethod
    def stop_engine(self) -> None:
        pass


# Concrete class providing implementation details of the Car interface.
class SportsCar(Car):

    def __init__(self, brand: str, model: str):
        self.brand = brand
        self.model = model
        self.is_engine_on = False
        self.current_speed = 0
        self.current_gear = 0

    def start_engine(self) -> None:
        self.is_engine_on = True
        print(f"{self.brand} {self.model} : Engine starts with a roar!")

    def shift_gear(self, gear: int) -> None:
        if not self.is_engine_on:
            print(
                f"{self.brand} {self.model} : Engine is off! Cannot Shift Gear."
            )
            return
        self.current_gear = gear
        print(f"{self.brand} {self.model} : Shifted to gear {self.current_gear}")

    def accelerate(self) -> None:
        if not self.is_engine_on:
            print(
                f"{self.brand} {self.model} : Engine is off! Cannot accelerate."
            )
            return
        self.current_speed += 20
        print(
            f"{self.brand} {self.model} : Accelerating to {self.current_speed} km/h"
        )

    def brake(self) -> None:
        self.current_speed -= 20
        if self.current_speed < 0:
            self.current_speed = 0
        print(
            f"{self.brand} {self.model} : Braking! Speed is now {self.current_speed} km/h"
        )

    def stop_engine(self) -> None:
        self.is_engine_on = False
        self.current_gear = 0
        self.current_speed = 0
        print(f"{self.brand} {self.model} : Engine turned off.")


# Main Execution
def main():
    my_car: Car = SportsCar("Ford", "Mustang")

    my_car.start_engine()
    my_car.shift_gear(1)
    my_car.accelerate()
    my_car.shift_gear(2)
    my_car.accelerate()
    my_car.brake()
    my_car.stop_engine()


if __name__ == "__main__":
    main()