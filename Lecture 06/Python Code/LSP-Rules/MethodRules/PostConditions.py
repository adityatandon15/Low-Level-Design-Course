# A Postcondition must be satisfied after a method is executed.
# Subclasses can strengthen the Postcondition but cannot weaken it.


class Car:

    def __init__(self):
        self._speed = 0

    def accelerate(self) -> None:
        print("Accelerating")
        self._speed += 20

    # PostCondition: Speed must reduce after brake
    def brake(self) -> None:
        print("Applying brakes")
        self._speed -= 20


# Subclass can strengthen postcondition - Does not violate LSP
class HybridCar(Car):

    def __init__(self):
        super().__init__()
        self.__charge = 0

    # PostCondition: Speed must reduce after brake
    # PostCondition: Charge must increase.
    def brake(self) -> None:
        print("Applying brakes")
        self._speed -= 20
        self.__charge += 10


# Main Execution
def main():
    hybrid_car: Car = HybridCar()
    hybrid_car.brake()  # Works fine: HybridCar reduces speed and also increases charge.

    # Client feels no difference in substituting Hybrid car in place of Car.


if __name__ == "__main__":
    main()
