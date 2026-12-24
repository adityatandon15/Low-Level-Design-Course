# Simple NPC class — no Prototype
class NPC:

    # "Heavy" constructor: every field must be provided
    def __init__(self, name: str, health: int, attack: int, defense: int):
        # call database
        # complex calc
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        print(f"Creating NPC '{name}' [HP:{health}, ATK:{attack}, DEF:{defense}]")

    def describe(self) -> None:
        print(f"  NPC: {self.name} | HP={self.health} ATK={self.attack} DEF={self.defense}")


# Main Execution
def main():
    # Base Alien
    alien = NPC("Alien", 30, 5, 2)
    alien.describe()

    # Powerful Alien — must re-pass all stats, easy to make mistakes
    alien2 = NPC("Powerful Alien", 30, 5, 5)
    alien2.describe()

    # If you want 100 aliens, you'd repeat this 100 times…


if __name__ == "__main__":
    main()
