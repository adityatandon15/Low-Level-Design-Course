# Method Argument Rule :
# Subtype method arguments can be identical or wider than the supertype
# Python does not check argument types at runtime, so following this rule is up to us
# (type checkers like mypy report an error when an override narrows an argument type).


class Parent:

    def print(self, msg: str) -> None:
        print(f"Parent: {msg}")


class Child(Parent):

    def print(self, msg: str) -> None:
        print(f"Child: {msg}")


# Client that passes a str msg as the client expects.
class Client:

    def __init__(self, p: Parent):
        self.__p = p

    def print_msg(self) -> None:
        self.__p.print("Hello")


# Main Execution
def main():
    parent: Parent = Parent()
    child: Parent = Child()

    client = Client(parent)
    # client = Client(child)

    client.print_msg()


if __name__ == "__main__":
    main()
