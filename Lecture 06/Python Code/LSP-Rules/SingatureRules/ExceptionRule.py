# Exception Rule:
# A subclass should throw fewer or narrower exceptions
# (but not additional or broader exceptions) than the parent.
# Python has no checked exceptions, so nothing enforces this rule for us.
# It is the developer's responsibility to follow it.

"""
└── Exception                          # Conditions your application might want to catch
    ├── OSError                        # I/O failures (IOError is an alias)
    │   ├── FileNotFoundError
    │   ├── PermissionError
    │   └── TimeoutError
    ├── EOFError
    ├── ImportError
    │   └── ModuleNotFoundError
    ├── ArithmeticError
    │   ├── ZeroDivisionError          # e.g. divide by zero
    │   └── OverflowError
    ├── LookupError
    │   ├── IndexError                 # list index out of range
    │   └── KeyError                   # key not found in dict
    ├── AttributeError                 # e.g. calling a method on None
    ├── TypeError
    ├── ValueError                     # e.g. int("abc")
    └── RuntimeError
        ├── NotImplementedError
        └── RecursionError
"""


class Parent:

    # Raises: ArithmeticError
    def get_value(self) -> None:
        raise ArithmeticError("Parent error")


# Subclass overrides get_value and throws the narrower exception.
# In Python ArithmeticError is not a child of RuntimeError (as it is in Java),
# so here ArithmeticError is the broad exception and ZeroDivisionError the narrow one.
class Child(Parent):

    # Raises: ZeroDivisionError
    def get_value(self) -> None:
        raise ZeroDivisionError("Child error")
        # raise Exception("Child error")  # This is wrong: the client would not catch it


# Client that invokes get_value and catches the parent exception type
class Client:

    def __init__(self, p: Parent):
        self.__p = p

    def take_value(self) -> None:
        try:
            self.__p.get_value()
        except ArithmeticError as e:
            print(f"ArithmeticError occurred: {e}")


# Main Execution
def main():
    parent = Parent()
    child = Child()

    client = Client(parent)
    # client = Client(child)

    client.take_value()


if __name__ == "__main__":
    main()
