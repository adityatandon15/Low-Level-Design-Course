from abc import ABC, abstractmethod


# Separate interface for 2D shapes
class TwoDimensionalShape(ABC):

    @abstractmethod
    def area(self) -> float:
        pass


# Separate interface for 3D shapes
class ThreeDimensionalShape(ABC):

    @abstractmethod
    def area(self) -> float:
        pass

    @abstractmethod
    def volume(self) -> float:
        pass


# Square implements only the 2D interface
class Square(TwoDimensionalShape):

    def __init__(self, s: float):
        self.__side = s

    def area(self) -> float:
        return self.__side * self.__side


# Rectangle implements only the 2D interface
class Rectangle(TwoDimensionalShape):

    def __init__(self, l: float, w: float):
        self.__length = l
        self.__width = w

    def area(self) -> float:
        return self.__length * self.__width


# Cube implements the 3D interface
class Cube(ThreeDimensionalShape):

    def __init__(self, s: float):
        self.__side = s

    def area(self) -> float:
        return 6 * self.__side * self.__side

    def volume(self) -> float:
        return self.__side * self.__side * self.__side


# Main Execution
def main():
    square: TwoDimensionalShape = Square(5.0)
    rectangle: TwoDimensionalShape = Rectangle(4.0, 6.0)
    cube: ThreeDimensionalShape = Cube(3.0)

    print(f"Square Area: {square.area()}")
    print(f"Rectangle Area: {rectangle.area()}")
    print(f"Cube Area: {cube.area()}")
    print(f"Cube Volume: {cube.volume()}")


if __name__ == "__main__":
    main()
