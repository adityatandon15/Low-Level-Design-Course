from abc import ABC, abstractmethod


# Single interface for all shapes (Violates ISP)
class Shape(ABC):

    @abstractmethod
    def area(self) -> float:
        pass

    @abstractmethod
    def volume(self) -> float:  # 2D shapes don't have volume!
        pass


# Square is a 2D shape but is forced to implement volume()
class Square(Shape):

    def __init__(self, s: float):
        self.__side = s

    def area(self) -> float:
        return self.__side * self.__side

    def volume(self) -> float:
        raise NotImplementedError("Volume not applicable for Square")  # Unnecessary method


# Rectangle is also a 2D shape but is forced to implement volume()
class Rectangle(Shape):

    def __init__(self, l: float, w: float):
        self.__length = l
        self.__width = w

    def area(self) -> float:
        return self.__length * self.__width

    def volume(self) -> float:
        raise NotImplementedError("Volume not applicable for Rectangle")  # Unnecessary method


# Cube is a 3D shape, so it actually has a volume
class Cube(Shape):

    def __init__(self, s: float):
        self.__side = s

    def area(self) -> float:
        return 6 * self.__side * self.__side

    def volume(self) -> float:
        return self.__side * self.__side * self.__side


# Main Execution
def main():
    square: Shape = Square(5.0)
    rectangle: Shape = Rectangle(4.0, 6.0)
    cube: Shape = Cube(3.0)

    print(f"Square Area: {square.area()}")
    print(f"Rectangle Area: {rectangle.area()}")
    print(f"Cube Area: {cube.area()}")
    print(f"Cube Volume: {cube.volume()}")

    try:
        print(f"Square Volume: {square.volume()}")  # Will throw an exception
    except NotImplementedError as e:
        print(f"Exception: {e}")


if __name__ == "__main__":
    main()
