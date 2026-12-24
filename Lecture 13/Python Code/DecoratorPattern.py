from abc import ABC, abstractmethod


# Component Interface: defines a common interface for Mario and all power-up decorators.
class Character(ABC):

    @abstractmethod
    def get_abilities(self) -> str:
        pass


# Concrete Component: Basic Mario character with no power-ups.
class Mario(Character):

    def get_abilities(self) -> str:
        return "Mario"


# Abstract Decorator: CharacterDecorator "is-a" Character and "has-a" Character.
class CharacterDecorator(Character):

    def __init__(self, c: Character):
        self._character = c  # Wrapped component


# Concrete Decorator: Height-Increasing Power-Up.
class HeightUp(CharacterDecorator):

    def __init__(self, c: Character):
        super().__init__(c)

    def get_abilities(self) -> str:
        return self._character.get_abilities() + " with HeightUp"


# Concrete Decorator: Gun Shooting Power-Up.
class GunPowerUp(CharacterDecorator):

    def __init__(self, c: Character):
        super().__init__(c)

    def get_abilities(self) -> str:
        return self._character.get_abilities() + " with Gun"


# Concrete Decorator: Star Power-Up (temporary ability).
class StarPowerUp(CharacterDecorator):

    def __init__(self, c: Character):
        super().__init__(c)

    def get_abilities(self) -> str:
        return self._character.get_abilities() + " with Star Power (Limited Time)"


# Main Execution
def main():
    # Create a basic Mario character.
    mario: Character = Mario()
    print(f"Basic Character: {mario.get_abilities()}")

    # Decorate Mario with a HeightUp power-up.
    mario = HeightUp(mario)
    print(f"After HeightUp: {mario.get_abilities()}")

    # Decorate Mario further with a GunPowerUp.
    mario = GunPowerUp(mario)
    print(f"After GunPowerUp: {mario.get_abilities()}")

    # Finally, add a StarPowerUp decoration.
    mario = StarPowerUp(mario)
    print(f"After StarPowerUp: {mario.get_abilities()}")


if __name__ == "__main__":
    main()
