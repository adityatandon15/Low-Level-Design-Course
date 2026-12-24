class SportsCar:
    def __init__(self, brand: str, model: str):
        self.brand = brand
        self.model = model
        # Encapsulated instance variables (prefixed with __ to simulate private fields)
        self.__is_engine_on: bool = False
        self.__current_speed: int = 0
        self.__current_gear: int = 0
        self.__tyre_company: str | None = None

    # Getter for speed
    @property
    def speed(self) -> int:
        return self.__current_speed

    # Getter and Setter for tyre_company using Python properties
    @property
    def tyre_company(self) -> str | None:
        return self.__tyre_company

    @tyre_company.setter
    def tyre_company(self, company: str) -> None:
        self.__tyre_company = company

    def start_engine(self) -> None:
        self.__is_engine_on = True
        print(f"{self.brand} {self.model} : Engine starts with a roar!")

    def shift_gear(self, gear: int) -> None:
        self.__current_gear = gear
        print(f"{self.brand} {self.model} : Shifted to gear {self.__current_gear}")

    def accelerate(self) -> None:
        if not self.__is_engine_on:
            print(f"{self.brand} {self.model} : Engine is off! Cannot accelerate.")
            return
        self.__current_speed += 20
        print(f"{self.brand} {self.model} : Accelerating to {self.__current_speed} km/h")

    def brake(self) -> None:
        self.__current_speed -= 20
        if self.__current_speed < 0:
            self.__current_speed = 0
        print(f"{self.brand} {self.model} : Braking! Speed is now {self.__current_speed} km/h")

    def stop_engine(self) -> None:
        self.__is_engine_on = False
        self.__current_gear = 0
        self.__current_speed = 0
        print(f"{self.brand} {self.model} : Engine turned off.")


# Main Execution
if __name__ == "__main__":
    my_sports_car = SportsCar("Ford", "Mustang")

    my_sports_car.start_engine()
    my_sports_car.shift_gear(1)
    my_sports_car.accelerate()
    my_sports_car.shift_gear(2)
    my_sports_car.accelerate()
    my_sports_car.brake()
    my_sports_car.stop_engine()

    # Setting arbitrary value directly to speed raises an AttributeError because it is encapsulated:
    # my_sports_car.__current_speed = 500  # Creates a new instance variable instead of modifying the private one

    # Accessing speed via the property getter
    print(f"Current Speed of My Sports Car is {my_sports_car.speed}")