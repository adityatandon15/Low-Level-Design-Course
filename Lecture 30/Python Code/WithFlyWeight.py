INT_BYTES = 4  # Size of an int in Java/C++, used to estimate the memory usage


# Flyweight - Stores INTRINSIC state only
class AsteroidFlyweight:

    def __init__(self, l: int, w: int, wt: int, col: str, tex: str, mat: str):
        # Intrinsic properties (shared among asteroids of same type)
        self.__length = l
        self.__width = w
        self.__weight = wt
        self.__color = col
        self.__texture = tex
        self.__material = mat

    def render(self, pos_x: int, pos_y: int, velocity_x: int, velocity_y: int) -> None:
        print(
            f"Rendering {self.__color}, {self.__texture}, {self.__material}"
            f" asteroid at ({pos_x},{pos_y})"
            f" Size: {self.__length}x{self.__width}"
            f" Velocity: ({velocity_x}, {velocity_y})"
        )

    @staticmethod
    def get_memory_usage() -> int:
        return (
            INT_BYTES * 3  # length, width, weight
            + 40 * 3  # Approximate string data
        )


# Flyweight Factory
class AsteroidFactory:
    __flyweights: dict[str, AsteroidFlyweight] = {}

    @classmethod
    def get_asteroid(
        cls, length: int, width: int, weight: int, color: str, texture: str, material: str
    ) -> AsteroidFlyweight:
        key = f"{length}_{width}_{weight}_{color}_{texture}_{material}"

        if key not in cls.__flyweights:
            cls.__flyweights[key] = AsteroidFlyweight(length, width, weight, color, texture, material)

        return cls.__flyweights[key]

    @classmethod
    def get_flyweight_count(cls) -> int:
        return len(cls.__flyweights)

    @classmethod
    def get_total_flyweight_memory(cls) -> int:
        return len(cls.__flyweights) * AsteroidFlyweight.get_memory_usage()

    @classmethod
    def cleanup(cls) -> None:
        cls.__flyweights.clear()


# Context - Stores EXTRINSIC state only
class AsteroidContext:

    def __init__(self, fw: AsteroidFlyweight, pos_x: int, pos_y: int, vel_x: int, vel_y: int):
        self.__flyweight = fw
        self.__pos_x = pos_x  # 8 bytes (position)
        self.__pos_y = pos_y
        self.__velocity_x = vel_x  # 8 bytes (velocity)
        self.__velocity_y = vel_y

    def render(self) -> None:
        self.__flyweight.render(self.__pos_x, self.__pos_y, self.__velocity_x, self.__velocity_y)

    @staticmethod
    def get_memory_usage() -> int:
        return 8 + INT_BYTES * 4  # approximate pointer + ints


class SpaceGameWithFlyweight:

    def __init__(self):
        self.__asteroids: list[AsteroidContext] = []

    def spawn_asteroids(self, count: int) -> None:
        print(f"\n=== Spawning {count} asteroids ===")

        colors = ["Red", "Blue", "Gray"]
        textures = ["Rocky", "Metallic", "Icy"]
        materials = ["Iron", "Stone", "Ice"]
        sizes = [25, 35, 45]

        for i in range(count):
            type = i % 3

            flyweight = AsteroidFactory.get_asteroid(
                sizes[type], sizes[type], sizes[type] * 10,
                colors[type], textures[type], materials[type],
            )

            self.__asteroids.append(AsteroidContext(
                flyweight,
                100 + i * 50,  # Simple x: 100, 150, 200, 250...
                200 + i * 30,  # Simple y: 200, 230, 260, 290...
                1,  # All move right with velocity 1
                2,  # All move down with velocity 2
            ))

        print(f"Created {len(self.__asteroids)} asteroid contexts")
        print(f"Total flyweight objects: {AsteroidFactory.get_flyweight_count()}")

    def render_all(self) -> None:
        print("\n--- Rendering first 5 asteroids ---")
        for asteroid in self.__asteroids[:5]:
            asteroid.render()

    def calculate_memory_usage(self) -> int:
        context_memory = len(self.__asteroids) * AsteroidContext.get_memory_usage()
        flyweight_memory = AsteroidFactory.get_total_flyweight_memory()
        return context_memory + flyweight_memory

    def get_asteroid_count(self) -> int:
        return len(self.__asteroids)


# Main Execution
def main():
    ASTEROID_COUNT = 1_000_000

    print("\nTESTING WITH FLYWEIGHT PATTERN")
    game = SpaceGameWithFlyweight()

    game.spawn_asteroids(ASTEROID_COUNT)

    # Show first 5 asteroids to see the pattern
    game.render_all()

    # Calculate and display memory usage
    total_memory = game.calculate_memory_usage()

    print("\n=== MEMORY USAGE ===")
    print(f"Total asteroids: {ASTEROID_COUNT}")
    print(f"Memory per asteroid: {AsteroidContext.get_memory_usage()} bytes")
    print(f"Total memory used: {total_memory} bytes")
    print(f"Memory in MB: {total_memory / (1024.0 * 1024.0)} MB")


if __name__ == "__main__":
    main()
