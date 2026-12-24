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


# Observer Pattern - for future notification service
class IObserver(ABC):

    @abstractmethod
    def update(self, msg: str) -> None:
        pass


# Sample observer implementation
class ConsoleNotifier(IObserver):

    def update(self, msg: str) -> None:
        print(f"[Notification] {msg}")


# Symbol/Mark class
class Symbol:

    def __init__(self, m: str):
        self.__mark = m

    @property
    def mark(self) -> str:
        return self.__mark


# Board class - Dumb object that only manages the grid
class Board:

    def __init__(self, s: int):
        self.__size = s
        self.__empty_cell = Symbol("-")
        self.__grid: list[list[Symbol]] = [
            [self.__empty_cell for _ in range(self.__size)] for _ in range(self.__size)
        ]

    def is_cell_empty(self, row: int, col: int) -> bool:
        if row < 0 or row >= self.__size or col < 0 or col >= self.__size:
            return False
        return self.__grid[row][col] is self.__empty_cell

    def place_mark(self, row: int, col: int, mark: Symbol) -> bool:
        if row < 0 or row >= self.__size or col < 0 or col >= self.__size:
            return False
        if not self.is_cell_empty(row, col):
            return False
        self.__grid[row][col] = mark
        return True

    def get_cell(self, row: int, col: int) -> Symbol:
        if row < 0 or row >= self.__size or col < 0 or col >= self.__size:
            return self.__empty_cell
        return self.__grid[row][col]

    @property
    def size(self) -> int:
        return self.__size

    @property
    def empty_cell(self) -> Symbol:
        return self.__empty_cell

    def display(self) -> None:
        print("\n  ", end="")
        for i in range(self.__size):
            print(i, end=" ")
        print()

        for i in range(self.__size):
            print(i, end=" ")
            for j in range(self.__size):
                print(self.__grid[i][j].mark, end=" ")
            print()
        print()


# Player class
class TicTacToePlayer:

    def __init__(self, player_id: int, n: str, s: Symbol):
        self.__player_id = player_id
        self.__name = n
        self.__symbol = s
        self.__score = 0

    # Getters and setters
    @property
    def name(self) -> str:
        return self.__name

    @property
    def symbol(self) -> Symbol:
        return self.__symbol

    @property
    def score(self) -> int:
        return self.__score

    def increment_score(self) -> None:
        self.__score += 1


# Strategy Pattern for game rules
class TicTacToeRules(ABC):

    @abstractmethod
    def is_valid_move(self, board: Board, row: int, col: int) -> bool:
        pass

    @abstractmethod
    def check_win_condition(self, board: Board, symbol: Symbol) -> bool:
        pass

    @abstractmethod
    def check_draw_condition(self, board: Board) -> bool:
        pass


# Standard Tic Tac Toe rules
class StandardTicTacToeRules(TicTacToeRules):

    def is_valid_move(self, board: Board, row: int, col: int) -> bool:
        return board.is_cell_empty(row, col)

    def check_win_condition(self, board: Board, symbol: Symbol) -> bool:
        size = board.size

        # Check rows
        for i in range(size):
            win = True
            for j in range(size):
                if board.get_cell(i, j) is not symbol:
                    win = False
                    break
            if win:
                return True

        # Check columns
        for j in range(size):
            win = True
            for i in range(size):
                if board.get_cell(i, j) is not symbol:
                    win = False
                    break
            if win:
                return True

        # Check main diagonal
        win = True
        for i in range(size):
            if board.get_cell(i, i) is not symbol:
                win = False
                break
        if win:
            return True

        # Check anti-diagonal
        win = True
        for i in range(size):
            if board.get_cell(i, size - 1 - i) is not symbol:
                win = False
                break
        return win

    # If all cells are filled and no winner
    def check_draw_condition(self, board: Board) -> bool:
        size = board.size
        for i in range(size):
            for j in range(size):
                if board.get_cell(i, j) is board.empty_cell:
                    return False
        return True


# Game class --> Observable
class TicTacToeGame:

    def __init__(self, board_size: int):
        self.__board = Board(board_size)
        self.__players: deque[TicTacToePlayer] = deque()
        self.__rules: TicTacToeRules = StandardTicTacToeRules()
        self.__observers: list[IObserver] = []
        self.__game_over = False

    def add_player(self, player: TicTacToePlayer) -> None:
        self.__players.append(player)

    def add_observer(self, observer: IObserver) -> None:
        self.__observers.append(observer)

    def notify(self, msg: str) -> None:
        for observer in self.__observers:
            observer.update(msg)

    def play(self) -> None:
        if len(self.__players) < 2:
            print("Need at least 2 players!")
            return

        self.notify("Tic Tac Toe Game Started!")

        reader = IntReader()

        while not self.__game_over:
            self.__board.display()

            # Take out the current player from deque
            current_player = self.__players[0]
            print(
                f"{current_player.name} ({current_player.symbol.mark}) - Enter row and column: ",
                end="", flush=True,
            )

            row = reader.next_int()
            col = reader.next_int()

            # check if move is valid
            if self.__rules.is_valid_move(self.__board, row, col):
                self.__board.place_mark(row, col, current_player.symbol)
                self.notify(f"{current_player.name} played ({row},{col})")

                if self.__rules.check_win_condition(self.__board, current_player.symbol):
                    self.__board.display()
                    print(f"{current_player.name} wins!")
                    current_player.increment_score()

                    self.notify(f"{current_player.name} wins!")

                    self.__game_over = True
                elif self.__rules.check_draw_condition(self.__board):
                    self.__board.display()

                    print("It's a draw!")
                    self.notify("Game is Draw!")

                    self.__game_over = True
                else:
                    # Move player to back of queue
                    self.__players.popleft()
                    self.__players.append(current_player)
            else:
                print("Invalid move! Try again.")


# Enum & Factory Pattern for game creation
class GameType(Enum):
    STANDARD = auto()


class TicTacToeGameFactory:

    @staticmethod
    def create_game(gt: GameType, board_size: int) -> TicTacToeGame | None:
        if gt == GameType.STANDARD:
            return TicTacToeGame(board_size)
        return None


# Main Execution
def main():
    print("=== TIC TAC TOE GAME ===")

    # Create game with custom board size
    reader = IntReader()
    print("Enter board size (e.g., 3 for 3x3): ", end="", flush=True)
    board_size = reader.next_int()

    game = TicTacToeGameFactory.create_game(GameType.STANDARD, board_size)

    # Add observer
    notifier: IObserver = ConsoleNotifier()
    game.add_observer(notifier)

    # Create players with custom symbols
    player1 = TicTacToePlayer(1, "Aditya", Symbol("X"))
    player2 = TicTacToePlayer(2, "Harshita", Symbol("O"))

    game.add_player(player1)
    game.add_player(player2)

    # Play the game
    game.play()


if __name__ == "__main__":
    main()
