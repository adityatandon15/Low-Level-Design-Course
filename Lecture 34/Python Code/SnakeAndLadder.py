import random
from abc import ABC, abstractmethod
from collections import deque
from enum import Enum, auto


# Reads whole numbers typed by the user, separated by spaces or new lines
# (does the job of Java's Scanner.nextInt()).
class IntReader:

    def __init__(self):
        self.__tokens: deque[str] = deque()

    def next_int(self) -> int:
        while not self.__tokens:
            self.__tokens.extend(input().split())
        return int(self.__tokens.popleft())


# Observer Pattern
class IObserver(ABC):

    @abstractmethod
    def update(self, msg: str) -> None:
        pass


# Sample observer implementation
class SnakeAndLadderConsoleNotifier(IObserver):

    def update(self, msg: str) -> None:
        print(f"[NOTIFICATION] {msg}")


# Dice class
class Dice:

    def __init__(self, f: int):
        self.__faces = f

    def roll(self) -> int:
        return int(random.random() * self.__faces) + 1


# Base class for Snake and Ladder (both have start and end positions)
class BoardEntity(ABC):

    def __init__(self, start: int, end: int):
        self._start_position = start
        self._end_position = end

    @property
    def start(self) -> int:
        return self._start_position

    @property
    def end(self) -> int:
        return self._end_position

    @abstractmethod
    def display(self) -> None:
        pass

    @abstractmethod
    def name(self) -> str:
        pass


# Snake class
class Snake(BoardEntity):

    def __init__(self, start: int, end: int):
        super().__init__(start, end)
        if end >= start:
            print("Invalid snake! End must be less than start.")

    def display(self) -> None:
        print(f"Snake: {self._start_position} -> {self._end_position}")

    def name(self) -> str:
        return "SNAKE"


# Ladder class
class Ladder(BoardEntity):

    def __init__(self, start: int, end: int):
        super().__init__(start, end)
        if end <= start:
            print("Invalid ladder! End must be greater than start.")

    def display(self) -> None:
        print(f"Ladder: {self._start_position} -> {self._end_position}")

    def name(self) -> str:
        return "LADDER"


# Board class
class Board:

    def __init__(self, s: int):
        self.__size = s * s  # m*m board
        self.__snakes_and_ladders: list[BoardEntity] = []
        self.__board_entities: dict[int, BoardEntity] = {}

    def can_add_entity(self, position: int) -> bool:
        return position not in self.__board_entities

    def add_board_entity(self, board_entity: BoardEntity) -> None:
        if self.can_add_entity(board_entity.start):
            self.__snakes_and_ladders.append(board_entity)
            self.__board_entities[board_entity.start] = board_entity

    def setup_board(self, strategy: "BoardSetupStrategy") -> None:
        strategy.setup_board(self)

    def get_entity(self, position: int) -> BoardEntity | None:
        return self.__board_entities.get(position)

    @property
    def board_size(self) -> int:
        return self.__size

    def display(self) -> None:
        print("\n=== Board Configuration ===")
        print(f"Board Size: {self.__size} cells")

        snake_count = 0
        ladder_count = 0
        for entity in self.__snakes_and_ladders:
            if entity.name() == "SNAKE":
                snake_count += 1
            else:
                ladder_count += 1

        print(f"\nSnakes: {snake_count}")
        for entity in self.__snakes_and_ladders:
            if entity.name() == "SNAKE":
                entity.display()

        print(f"\nLadders: {ladder_count}")
        for entity in self.__snakes_and_ladders:
            if entity.name() == "LADDER":
                entity.display()
        print("=========================")


# Strategy Pattern for Board Setup
class BoardSetupStrategy(ABC):

    @abstractmethod
    def setup_board(self, board: Board) -> None:
        pass


# Random Strategy with difficulty levels
class RandomBoardSetupStrategy(BoardSetupStrategy):

    class Difficulty(Enum):
        EASY = auto()  # More ladders, fewer snakes
        MEDIUM = auto()  # Equal snakes and ladders
        HARD = auto()  # More snakes, fewer ladders

    def __init__(self, d: "RandomBoardSetupStrategy.Difficulty"):
        self.__difficulty = d

    def __setup_with_probability(self, board: Board, snake_probability: float) -> None:
        board_size = board.board_size
        total_entities = board_size // 10  # Roughly 10% of board has entities

        for _ in range(total_entities):
            prob = random.random()

            if prob < snake_probability:
                # Add snake
                attempts = 0
                while attempts < 50:
                    start = int(random.random() * (board_size - 10)) + 10
                    end = int(random.random() * (start - 1)) + 1

                    if board.can_add_entity(start):
                        board.add_board_entity(Snake(start, end))
                        break
                    attempts += 1
            else:
                # Add ladder
                attempts = 0
                while attempts < 50:
                    start = int(random.random() * (board_size - 10)) + 1
                    end = int(random.random() * (board_size - start)) + start + 1

                    if board.can_add_entity(start) and end < board_size:
                        board.add_board_entity(Ladder(start, end))
                        break
                    attempts += 1

    def setup_board(self, board: Board) -> None:
        if self.__difficulty == self.Difficulty.EASY:
            self.__setup_with_probability(board, 0.3)  # 30% snakes, 70% ladders
        elif self.__difficulty == self.Difficulty.MEDIUM:
            self.__setup_with_probability(board, 0.5)  # 50% snakes, 50% ladders
        elif self.__difficulty == self.Difficulty.HARD:
            self.__setup_with_probability(board, 0.7)  # 70% snakes, 30% ladders


# Custom Strategy - User provides count
class CustomCountBoardSetupStrategy(BoardSetupStrategy):

    def __init__(self, snakes: int, ladders: int, random_positions: bool):
        self.__num_snakes = snakes
        self.__num_ladders = ladders
        self.__random_positions = random_positions
        # Python tuples replace the Pair helper class of the Java version
        self.__snake_positions: list[tuple[int, int]] = []
        self.__ladder_positions: list[tuple[int, int]] = []

    def add_snake_position(self, start: int, end: int) -> None:
        self.__snake_positions.append((start, end))

    def add_ladder_position(self, start: int, end: int) -> None:
        self.__ladder_positions.append((start, end))

    def setup_board(self, board: Board) -> None:
        if self.__random_positions:
            # Random placement with user-defined counts
            board_size = board.board_size

            # Add snakes
            snakes_added = 0
            while snakes_added < self.__num_snakes:
                start = int(random.random() * (board_size - 10)) + 10
                end = int(random.random() * (start - 1)) + 1

                if board.can_add_entity(start):
                    board.add_board_entity(Snake(start, end))
                    snakes_added += 1

            # Add ladders
            ladders_added = 0
            while ladders_added < self.__num_ladders:
                start = int(random.random() * (board_size - 10)) + 1
                end = int(random.random() * (board_size - start)) + start + 1

                if board.can_add_entity(start) and end < board_size:
                    board.add_board_entity(Ladder(start, end))
                    ladders_added += 1
        else:
            # User-defined positions
            for start, end in self.__snake_positions:
                if board.can_add_entity(start):
                    board.add_board_entity(Snake(start, end))

            for start, end in self.__ladder_positions:
                if board.can_add_entity(start):
                    board.add_board_entity(Ladder(start, end))


# Standard Board Strategy - Traditional Snake & Ladder positions
class StandardBoardSetupStrategy(BoardSetupStrategy):

    def setup_board(self, board: Board) -> None:
        # Only works for 10x10 board (100 cells)
        if board.board_size != 100:
            print("Standard setup only works for 10x10 board!")
            return

        # Standard snake positions (based on traditional board)
        board.add_board_entity(Snake(99, 54))
        board.add_board_entity(Snake(95, 75))
        board.add_board_entity(Snake(92, 88))
        board.add_board_entity(Snake(89, 68))
        board.add_board_entity(Snake(74, 53))
        board.add_board_entity(Snake(64, 60))
        board.add_board_entity(Snake(62, 19))
        board.add_board_entity(Snake(49, 11))
        board.add_board_entity(Snake(46, 25))
        board.add_board_entity(Snake(16, 6))

        # Standard ladder positions
        board.add_board_entity(Ladder(2, 38))
        board.add_board_entity(Ladder(7, 14))
        board.add_board_entity(Ladder(8, 31))
        board.add_board_entity(Ladder(15, 26))
        board.add_board_entity(Ladder(21, 42))
        board.add_board_entity(Ladder(28, 84))
        board.add_board_entity(Ladder(36, 44))
        board.add_board_entity(Ladder(51, 67))
        board.add_board_entity(Ladder(71, 91))
        board.add_board_entity(Ladder(78, 98))
        board.add_board_entity(Ladder(87, 94))


# Player class
class SnakeAndLadderPlayer:

    def __init__(self, player_id: int, n: str):
        self.__player_id = player_id
        self.__name = n
        self.__position = 0
        self.__score = 0

    # Getters and Setters
    @property
    def name(self) -> str:
        return self.__name

    @property
    def position(self) -> int:
        return self.__position

    @position.setter
    def position(self, pos: int) -> None:
        self.__position = pos

    @property
    def score(self) -> int:
        return self.__score

    def increment_score(self) -> None:
        self.__score += 1


# Strategy Pattern for game rules
class SnakeAndLadderRules(ABC):

    @abstractmethod
    def is_valid_move(self, current_pos: int, dice_value: int, board_size: int) -> bool:
        pass

    @abstractmethod
    def calculate_new_position(self, current_pos: int, dice_value: int, board: Board) -> int:
        pass

    @abstractmethod
    def check_win_condition(self, position: int, board_size: int) -> bool:
        pass


# Standard rules
class StandardSnakeAndLadderRules(SnakeAndLadderRules):

    def is_valid_move(self, current_pos: int, dice_value: int, board_size: int) -> bool:
        return (current_pos + dice_value) <= board_size

    def calculate_new_position(self, current_pos: int, dice_value: int, board: Board) -> int:
        new_pos = current_pos + dice_value
        entity = board.get_entity(new_pos)

        if entity is not None:
            return entity.end
        return new_pos

    def check_win_condition(self, position: int, board_size: int) -> bool:
        return position == board_size


# Game class
class SnakeAndLadderGame:

    def __init__(self, b: Board, d: Dice):
        self.__board = b
        self.__dice = d
        self.__players: deque[SnakeAndLadderPlayer] = deque()
        self.__rules: SnakeAndLadderRules = StandardSnakeAndLadderRules()
        self.__observers: list[IObserver] = []
        self.__game_over = False

    def add_player(self, player: SnakeAndLadderPlayer) -> None:
        self.__players.append(player)

    def add_observer(self, observer: IObserver) -> None:
        self.__observers.append(observer)

    def notify(self, msg: str) -> None:
        for observer in self.__observers:
            observer.update(msg)

    def display_player_positions(self) -> None:
        print("\n=== Current Positions ===")
        for player in self.__players:
            print(f"{player.name}: {player.position}")
        print("=======================")

    def play(self) -> None:
        if len(self.__players) < 2:
            print("Need at least 2 players!")
            return

        self.notify("Game started")

        self.__board.display()

        while not self.__game_over:
            current_player = self.__players[0]

            print(f"\n{current_player.name}'s turn. Press Enter to roll dice...")
            input()

            dice_value = self.__dice.roll()
            print(f"Rolled: {dice_value}")

            current_pos = current_player.position

            if self.__rules.is_valid_move(current_pos, dice_value, self.__board.board_size):
                intermediate_pos = current_pos + dice_value
                new_pos = self.__rules.calculate_new_position(current_pos, dice_value, self.__board)

                current_player.position = new_pos

                # Check if player encountered snake or ladder
                entity = self.__board.get_entity(intermediate_pos)
                if entity is not None:
                    is_snake = entity.name() == "SNAKE"
                    if is_snake:
                        print(f"Oh no! Snake at {intermediate_pos}! Going down to {new_pos}")
                        self.notify(
                            f"{current_player.name} encountered snake at {intermediate_pos}"
                            f" now going down to {new_pos}"
                        )
                    else:
                        print(f"Great! Ladder at {intermediate_pos}! Going up to {new_pos}")
                        self.notify(
                            f"{current_player.name} encountered ladder at {intermediate_pos}"
                            f" now going up to {new_pos}"
                        )

                self.notify(f"{current_player.name} played. New Position : {new_pos}")
                self.display_player_positions()

                if self.__rules.check_win_condition(new_pos, self.__board.board_size):
                    print(f"\n{current_player.name} wins!")
                    current_player.increment_score()

                    self.notify(f"Game Ended. Winner is : {current_player.name}")
                    self.__game_over = True
                else:
                    # Move player to back of queue
                    self.__players.popleft()
                    self.__players.append(current_player)
            else:
                print(f"Need exact roll to reach {self.__board.board_size}!")
                # Move player to back of queue
                self.__players.popleft()
                self.__players.append(current_player)


# Factory Pattern
class SnakeAndLadderGameFactory:

    @staticmethod
    def create_standard_game() -> SnakeAndLadderGame:
        board = Board(10)  # Standard 10x10 board
        strategy: BoardSetupStrategy = StandardBoardSetupStrategy()
        board.setup_board(strategy)

        dice = Dice(6)  # Standard 6-faced dice

        return SnakeAndLadderGame(board, dice)

    @staticmethod
    def create_random_game(
        board_size: int, difficulty: RandomBoardSetupStrategy.Difficulty
    ) -> SnakeAndLadderGame:
        board = Board(board_size)
        strategy: BoardSetupStrategy = RandomBoardSetupStrategy(difficulty)
        board.setup_board(strategy)

        dice = Dice(6)

        return SnakeAndLadderGame(board, dice)

    @staticmethod
    def create_custom_game(board_size: int, strategy: BoardSetupStrategy) -> SnakeAndLadderGame:
        board = Board(board_size)
        board.setup_board(strategy)

        dice = Dice(6)

        return SnakeAndLadderGame(board, dice)


# Main Execution
def main():
    print("=== SNAKE AND LADDER GAME ===")

    game: SnakeAndLadderGame | None = None

    print("Choose game setup:")
    print("1. Standard Game (10x10 board with traditional positions)")
    print("2. Random Game with Difficulty")
    print("3. Custom Game")

    reader = IntReader()
    choice = reader.next_int()

    if choice == 1:
        # Standard game
        game = SnakeAndLadderGameFactory.create_standard_game()

    elif choice == 2:
        # Random game with difficulty
        print("Enter board size (e.g., 10 for 10x10 board): ", end="", flush=True)
        board_size = reader.next_int()

        print("Choose difficulty:")
        print("1. Easy (more ladders)")
        print("2. Medium (balanced)")
        print("3. Hard (more snakes)")

        diff_choice = reader.next_int()

        if diff_choice == 1:
            diff = RandomBoardSetupStrategy.Difficulty.EASY
        elif diff_choice == 2:
            diff = RandomBoardSetupStrategy.Difficulty.MEDIUM
        elif diff_choice == 3:
            diff = RandomBoardSetupStrategy.Difficulty.HARD
        else:
            diff = RandomBoardSetupStrategy.Difficulty.MEDIUM

        game = SnakeAndLadderGameFactory.create_random_game(board_size, diff)

    elif choice == 3:
        # Custom game
        print("Enter board size (e.g., 10 for 10x10 board): ", end="", flush=True)
        board_size = reader.next_int()

        print("Choose custom setup type:")
        print("1. Specify counts only (random placement)")
        print("2. Specify exact positions")

        custom_choice = reader.next_int()

        print("Enter number of snakes: ", end="", flush=True)
        num_snakes = reader.next_int()
        print("Enter number of ladders: ", end="", flush=True)
        num_ladders = reader.next_int()

        if custom_choice == 1:
            strategy = CustomCountBoardSetupStrategy(num_snakes, num_ladders, True)
        else:
            strategy = CustomCountBoardSetupStrategy(num_snakes, num_ladders, False)

            # Get snake positions
            for i in range(num_snakes):
                print(f"Enter snake {i + 1} start and end positions: ", end="", flush=True)
                start = reader.next_int()
                end = reader.next_int()
                strategy.add_snake_position(start, end)

            # Get ladder positions
            for i in range(num_ladders):
                print(f"Enter ladder {i + 1} start and end positions: ", end="", flush=True)
                start = reader.next_int()
                end = reader.next_int()
                strategy.add_ladder_position(start, end)

        game = SnakeAndLadderGameFactory.create_custom_game(board_size, strategy)

    if game is None:
        print("Invalid choice!")
        return

    # Add observer
    notifier: IObserver = SnakeAndLadderConsoleNotifier()
    game.add_observer(notifier)

    # Create players
    print("Enter number of players: ", end="", flush=True)
    num_players = reader.next_int()

    for i in range(num_players):
        print(f"Enter name for player {i + 1}: ", end="", flush=True)
        name = input()
        player = SnakeAndLadderPlayer(i + 1, name)
        game.add_player(player)

    # Play the game
    game.play()


if __name__ == "__main__":
    main()
