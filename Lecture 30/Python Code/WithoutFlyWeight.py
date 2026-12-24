INT_BYTES = 4  # Size of an int in Java/C++, used to estimate the memory usage


class Asteroid:

    def __init__(
        self, l: int, w: int, wt: int, col: str, tex: str, mat: str,
        pos_x: int, pos_y: int, vel_x: int, vel_y: int,
    ):
        # Intrinsic properties (same for many asteroids) - DUPLICATED FOR EACH OBJECT
        self.__length = l
        self.__width = w
        self.__weight = wt
        self.__color = col
        self.__texture = tex
        self.__material = mat

        # Extrinsic properties (unique for each asteroid)
        self.__pos_x = pos_x
        self.__pos_y = pos_y
        self.__velocity_x = vel_x
        self.__velocity_y = vel_y

    def render(self) -> None:
        print(
            f"Rendering {self.__color}, {self.__texture}, {self.__material}"
            f" asteroid at ({self.__pos_x},{self.__pos_y})"
            f" Size: {self.__length}x{self.__width}"
            f" Velocity: ({self.__velocity_x}, {self.__velocity_y})"
        )

    # Calculate approximate memory usage per object
    @staticmethod
    def get_memory_usage() -> int:
        return (
            INT_BYTES * 7  # length, width, weight, x, y, velocity_x, velocity_y
            + 40 * 3  # Approximate string data (assuming average 10 chars each)
        )


class SpaceGame:

    def __init__(self):
        self.__asteroids: list[Asteroid] = []

    def spawn_asteroids(self, count: int) -> None:
        print(f"\n=== Spawning {count} asteroids ===")

        colors = ["Red", "Blue", "Gray"]
        textures = ["Rocky", "Metallic", "Icy"]
        materials = ["Iron", "Stone", "Ice"]
        sizes = [25, 35, 45]

        for i in range(count):
            type = i % 3

            self.__asteroids.append(Asteroid(
                sizes[type], sizes[type], sizes[type] * 10,
                colors[type], textures[type], materials[type],
                100 + i * 50,  # Simple x: 100, 150, 200, 250...
                200 + i * 30,  # Simple y: 200, 230, 260, 290...
                1,  # All move right with velocity 1
                2,  # All move down with velocity 2
            ))

        print(f"Created {len(self.__asteroids)} asteroid objects")

    def render_all(self) -> None:
        print("\n--- Rendering first 5 asteroids ---")
        for asteroid in self.__asteroids[:5]:
            asteroid.render()

    def calculate_memory_usage(self) -> int:
        return len(self.__asteroids) * Asteroid.get_memory_usage()

    def get_asteroid_count(self) -> int:
        return len(self.__asteroids)


# Main Execution
def main():
    ASTEROID_COUNT = 1_000_000

    print("\n TESTING WITHOUT FLYWEIGHT PATTERN")
    game = SpaceGame()

    game.spawn_asteroids(ASTEROID_COUNT)

    # Show first 5 asteroids to see the pattern
    game.render_all()

    # Calculate and display memory usage
    total_memory = game.calculate_memory_usage()

    print("\n=== MEMORY USAGE ===")
    print(f"Total asteroids: {ASTEROID_COUNT}")
    print(f"Memory per asteroid: {Asteroid.get_memory_usage()} bytes")
    print(f"Total memory used: {total_memory} bytes")
    print(f"Memory in MB: {total_memory / (1024.0 * 1024.0)} MB")


if __name__ == "__main__":
    main()
