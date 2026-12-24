import copy
from abc import ABC, abstractmethod


# Cloneable (aka Prototype) interface
class Cloneable(ABC):

    @abstractmethod
    def clone(self) -> "Cloneable":
        pass


class NPC(Cloneable):

    def __init__(self, name: str, health: int, attack: int, defense: int):
        # call database
        # complex calc
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        print(f"Setting up template NPC '{name}'")

    # the clone method required by Prototype
    # copy.copy() plays the role of the copy constructor: it copies all the fields
    # without calling __init__, so the heavy setup above is skipped.
    def clone(self) -> "NPC":
        cloned = copy.copy(self)
        print(f"Cloning NPC '{self.name}'")
        return cloned

    def describe(self) -> None:
        print(f"NPC {self.name} [HP={self.health} ATK={self.attack} DEF={self.defense}]")


# Main Execution
def main():
    # 1) build one "heavy" template
    alien = NPC("Alien", 30, 5, 2)

    # 2) quickly clone + tweak as many variants as you like:
    alien_copied1 = alien.clone()
    alien_copied1.describe()

    alien_copied2 = alien.clone()
    alien_copied2.name = "Powerful Alien"
    alien_copied2.health = 50
    alien_copied2.describe()


if __name__ == "__main__":
    main()
