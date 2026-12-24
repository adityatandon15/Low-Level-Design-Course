# Return Type Rule :
# Subtype overridden method return type should be either identical
# or narrower than the parent method's return type.
# This is also called return type covariance.
# Python does not enforce return types at runtime, but type checkers like mypy do.


class Animal:
    # some common Animal methods
    pass


class Dog(Animal):
    # Additional Dog methods specific to Dogs.
    pass


class Parent:

    def get_animal(self) -> Animal:
        print("Parent : Returning Animal instance")
        return Animal()


class Child(Parent):

    def get_animal(self) -> Animal:
        print("Child : Returning Dog instance")
        return Dog()


class Client:

    def __init__(self, p: Parent):
        self.__p = p

    def take_animal(self) -> None:
        self.__p.get_animal()


# Main Execution
def main():
    parent = Parent()
    child = Child()

    client = Client(child)
    # client = Client(parent)
    client.take_animal()


if __name__ == "__main__":
    main()
