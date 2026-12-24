import time
from abc import ABC, abstractmethod
from enum import Enum, auto


# Enums for better type safety
class Color(Enum):
    WHITE = auto()
    BLACK = auto()


class PieceType(Enum):
    KING = auto()
    QUEEN = auto()
    ROOK = auto()
    BISHOP = auto()
    KNIGHT = auto()
    PAWN = auto()


class GameStatus(Enum):
    WAITING = auto()
    IN_PROGRESS = auto()
    COMPLETED = auto()
    ABORTED = auto()


# Position class to represent coordinates
class Position:

    def __init__(self, r: int = 0, c: int = 0):
        self.__row = r
        self.__col = c

    @property
    def row(self) -> int:
        return self.__row

    @property
    def col(self) -> int:
        return self.__col

    def is_valid(self) -> bool:
        return 0 <= self.__row < 8 and 0 <= self.__col < 8

    # __eq__ and __hash__ let us use Position as a dictionary key
    def __eq__(self, obj: object) -> bool:
        if not isinstance(obj, Position):
            return False
        return self.__row == obj.row and self.__col == obj.col

    def __hash__(self) -> int:
        return hash((self.__row, self.__col))

    def __lt__(self, other: "Position") -> bool:
        return (self.__row, self.__col) < (other.row, other.col)

    def __str__(self) -> str:
        return f"({self.__row},{self.__col})"

    # Convert to chess notation (e.g., e4, f7)
    def to_chess_notation(self) -> str:
        file = chr(ord("a") + self.__col)
        rank = str(8 - self.__row)
        return file + rank


# Move class to represent a chess move
class Move:

    def __init__(self, f: Position, t: Position, p: "Piece", captured: "Piece | None"):
        self.__from_pos = f
        self.__to_pos = t
        self.__piece = p
        self.__captured_piece = captured

    # Named from_pos / to_pos because "from" is a reserved word in Python
    @property
    def from_pos(self) -> Position:
        return self.__from_pos

    @property
    def to_pos(self) -> Position:
        return self.__to_pos

    @property
    def piece(self) -> "Piece":
        return self.__piece

    @property
    def captured_piece(self) -> "Piece | None":
        return self.__captured_piece


# Abstract Piece class following Strategy Pattern
class Piece(ABC):

    def __init__(self, c: Color, t: PieceType):
        self._color = c
        self._type = t
        self._has_moved = False

    @property
    def color(self) -> Color:
        return self._color

    @property
    def type(self) -> PieceType:
        return self._type

    @property
    def has_moved(self) -> bool:
        return self._has_moved

    @has_moved.setter
    def has_moved(self, moved: bool) -> None:
        self._has_moved = moved

    @abstractmethod
    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        pass

    @abstractmethod
    def get_symbol(self) -> str:
        pass

    def __str__(self) -> str:
        color_str = "W" if self._color == Color.WHITE else "B"
        return color_str + self.get_symbol()


# Concrete Piece implementations
class King(Piece):

    def __init__(self, color: Color):
        super().__init__(color, PieceType.KING)

    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        moves: list[Position] = []
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

        for d_row, d_col in directions:
            new_pos = Position(current_pos.row + d_row, current_pos.col + d_col)
            if new_pos.is_valid() and not board.is_occupied_by_same_color(new_pos, self._color):
                moves.append(new_pos)
        return moves

    def get_symbol(self) -> str:
        return "K"


class Queen(Piece):

    def __init__(self, color: Color):
        super().__init__(color, PieceType.QUEEN)

    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        moves: list[Position] = []
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

        for d_row, d_col in directions:
            for i in range(1, 8):
                new_pos = Position(current_pos.row + d_row * i, current_pos.col + d_col * i)
                if not new_pos.is_valid():
                    break

                if board.is_occupied_by_same_color(new_pos, self._color):
                    break

                moves.append(new_pos)
                if board.is_occupied(new_pos):
                    break  # Stop after capturing
        return moves

    def get_symbol(self) -> str:
        return "Q"


class Rook(Piece):

    def __init__(self, color: Color):
        super().__init__(color, PieceType.ROOK)

    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        moves: list[Position] = []
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        for d_row, d_col in directions:
            for i in range(1, 8):
                new_pos = Position(current_pos.row + d_row * i, current_pos.col + d_col * i)
                if not new_pos.is_valid():
                    break

                if board.is_occupied_by_same_color(new_pos, self._color):
                    break

                moves.append(new_pos)
                if board.is_occupied(new_pos):
                    break  # Stop after capturing
        return moves

    def get_symbol(self) -> str:
        return "R"


class Bishop(Piece):

    def __init__(self, color: Color):
        super().__init__(color, PieceType.BISHOP)

    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        moves: list[Position] = []
        directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]

        for d_row, d_col in directions:
            for i in range(1, 8):
                new_pos = Position(current_pos.row + d_row * i, current_pos.col + d_col * i)
                if not new_pos.is_valid():
                    break

                if board.is_occupied_by_same_color(new_pos, self._color):
                    break

                moves.append(new_pos)
                if board.is_occupied(new_pos):
                    break  # Stop after capturing
        return moves

    def get_symbol(self) -> str:
        return "B"


class Knight(Piece):

    def __init__(self, color: Color):
        super().__init__(color, PieceType.KNIGHT)

    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        moves: list[Position] = []
        knight_moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]

        for d_row, d_col in knight_moves:
            new_pos = Position(current_pos.row + d_row, current_pos.col + d_col)
            if new_pos.is_valid() and not board.is_occupied_by_same_color(new_pos, self._color):
                moves.append(new_pos)
        return moves

    def get_symbol(self) -> str:
        return "N"


class Pawn(Piece):

    def __init__(self, color: Color):
        super().__init__(color, PieceType.PAWN)

    def get_possible_moves(self, current_pos: Position, board: "Board") -> list[Position]:
        moves: list[Position] = []
        direction = -1 if self._color == Color.WHITE else 1

        # Forward move
        one_step = Position(current_pos.row + direction, current_pos.col)
        if one_step.is_valid() and not board.is_occupied(one_step):
            moves.append(one_step)

            # Double move from starting position
            if not self._has_moved:
                two_step = Position(current_pos.row + 2 * direction, current_pos.col)
                if two_step.is_valid() and not board.is_occupied(two_step):
                    moves.append(two_step)

        # Diagonal captures
        left_capture = Position(current_pos.row + direction, current_pos.col - 1)
        right_capture = Position(current_pos.row + direction, current_pos.col + 1)

        if (
            left_capture.is_valid()
            and board.is_occupied(left_capture)
            and not board.is_occupied_by_same_color(left_capture, self._color)
        ):
            moves.append(left_capture)

        if (
            right_capture.is_valid()
            and board.is_occupied(right_capture)
            and not board.is_occupied_by_same_color(right_capture, self._color)
        ):
            moves.append(right_capture)

        return moves

    def get_symbol(self) -> str:
        return "P"


# Factory Pattern for creating pieces
class PieceFactory:

    @staticmethod
    def create_piece(type: PieceType, color: Color) -> Piece | None:
        if type == PieceType.KING:
            return King(color)
        elif type == PieceType.QUEEN:
            return Queen(color)
        elif type == PieceType.ROOK:
            return Rook(color)
        elif type == PieceType.BISHOP:
            return Bishop(color)
        elif type == PieceType.KNIGHT:
            return Knight(color)
        elif type == PieceType.PAWN:
            return Pawn(color)
        else:
            return None


# Board class - Dumb object that manages pieces
class Board:

    def __init__(self):
        # Initialize board to None
        self.__board: list[list[Piece | None]] = [[None] * 8 for _ in range(8)]
        self.__piece_positions: dict[Position, Piece] = {}
        self.initialize_board()

    def initialize_board(self) -> None:
        # Initialize white pieces
        self.place_piece(Position(7, 0), PieceFactory.create_piece(PieceType.ROOK, Color.WHITE))
        self.place_piece(Position(7, 1), PieceFactory.create_piece(PieceType.KNIGHT, Color.WHITE))
        self.place_piece(Position(7, 2), PieceFactory.create_piece(PieceType.BISHOP, Color.WHITE))
        self.place_piece(Position(7, 3), PieceFactory.create_piece(PieceType.QUEEN, Color.WHITE))
        self.place_piece(Position(7, 4), PieceFactory.create_piece(PieceType.KING, Color.WHITE))
        self.place_piece(Position(7, 5), PieceFactory.create_piece(PieceType.BISHOP, Color.WHITE))
        self.place_piece(Position(7, 6), PieceFactory.create_piece(PieceType.KNIGHT, Color.WHITE))
        self.place_piece(Position(7, 7), PieceFactory.create_piece(PieceType.ROOK, Color.WHITE))

        for i in range(8):
            self.place_piece(Position(6, i), PieceFactory.create_piece(PieceType.PAWN, Color.WHITE))

        # Initialize black pieces
        self.place_piece(Position(0, 0), PieceFactory.create_piece(PieceType.ROOK, Color.BLACK))
        self.place_piece(Position(0, 1), PieceFactory.create_piece(PieceType.KNIGHT, Color.BLACK))
        self.place_piece(Position(0, 2), PieceFactory.create_piece(PieceType.BISHOP, Color.BLACK))
        self.place_piece(Position(0, 3), PieceFactory.create_piece(PieceType.QUEEN, Color.BLACK))
        self.place_piece(Position(0, 4), PieceFactory.create_piece(PieceType.KING, Color.BLACK))
        self.place_piece(Position(0, 5), PieceFactory.create_piece(PieceType.BISHOP, Color.BLACK))
        self.place_piece(Position(0, 6), PieceFactory.create_piece(PieceType.KNIGHT, Color.BLACK))
        self.place_piece(Position(0, 7), PieceFactory.create_piece(PieceType.ROOK, Color.BLACK))

        for i in range(8):
            self.place_piece(Position(1, i), PieceFactory.create_piece(PieceType.PAWN, Color.BLACK))

    def place_piece(self, pos: Position, piece: Piece) -> None:
        self.__board[pos.row][pos.col] = piece
        self.__piece_positions[pos] = piece

    def remove_piece(self, pos: Position) -> None:
        self.__board[pos.row][pos.col] = None
        self.__piece_positions.pop(pos, None)

    def get_piece(self, pos: Position) -> Piece | None:
        return self.__board[pos.row][pos.col]

    def is_occupied(self, pos: Position) -> bool:
        return self.get_piece(pos) is not None

    def is_occupied_by_same_color(self, pos: Position, color: Color) -> bool:
        piece = self.get_piece(pos)
        return piece is not None and piece.color == color

    def move_piece(self, from_pos: Position, to_pos: Position) -> None:
        piece = self.get_piece(from_pos)
        if piece is not None:
            # Remove captured piece if any
            captured_piece = self.get_piece(to_pos)
            if captured_piece is not None:
                self.__piece_positions.pop(to_pos, None)

            # Move the piece
            self.__board[from_pos.row][from_pos.col] = None
            self.__board[to_pos.row][to_pos.col] = piece

            # Update piece positions map
            self.__piece_positions.pop(from_pos, None)
            self.__piece_positions[to_pos] = piece

            piece.has_moved = True

    def find_king(self, color: Color) -> Position:
        for pos, piece in self.__piece_positions.items():
            if piece.type == PieceType.KING and piece.color == color:
                return pos
        return Position(-1, -1)  # Invalid position if not found

    def get_all_pieces_of_color(self, color: Color) -> list[Position]:
        pieces: list[Position] = []
        for pos, piece in self.__piece_positions.items():
            if piece.color == color:
                pieces.append(pos)
        return pieces

    def display(self) -> None:
        cell_w = 3  # cell width

        # — horizontal border —
        def print_border() -> None:
            print("  +" + ("-" * cell_w + "+") * 8)

        # — column labels inside the grid —
        def print_labels() -> None:
            print("  |", end="")
            for f in "abcdefgh":
                pad = (cell_w - 1) // 2
                print(" " * pad + f + " " * (cell_w - 1 - pad) + "|", end="")
            print()

        # — top border —
        print_border()

        print_labels()

        # — border under labels —
        print_border()

        # — each rank of pieces —
        for rank in range(8, 0, -1):
            row = 8 - rank
            print(f"{rank} |", end="")

            for file in range(8):
                p = self.__board[row][file]
                s = str(p) if p is not None else "  "  # two spaces if empty

                # center a 2-char string in cell_w
                pad = (cell_w - 2) // 2
                print(" " * pad + s + " " * (cell_w - 2 - pad) + "|", end="")

            print(f" {rank}")
            print_border()

        # — bottom labels inside the grid —
        print_labels()

        # — final border —
        print_border()


# Chess Rules interface - Strategy Pattern for game rules
class ChessRules(ABC):

    @abstractmethod
    def is_valid_move(self, move: Move, board: Board) -> bool:
        pass

    @abstractmethod
    def is_in_check(self, color: Color, board: Board) -> bool:
        pass

    @abstractmethod
    def is_checkmate(self, color: Color, board: Board) -> bool:
        pass

    @abstractmethod
    def is_stalemate(self, color: Color, board: Board) -> bool:
        pass

    @abstractmethod
    def would_move_cause_check(self, move: Move, board: Board, king_color: Color) -> bool:
        pass


class StandardChessRules(ChessRules):

    def is_valid_move(self, move: Move, board: Board) -> bool:
        piece = move.piece
        possible_moves = piece.get_possible_moves(move.from_pos, board)

        # Check if the target position is in possible moves
        valid_destination = False
        for pos in possible_moves:
            if pos == move.to_pos:
                valid_destination = True
                break

        if not valid_destination:
            return False

        # Check if move would put own king in check
        return not self.would_move_cause_check(move, board, piece.color)

    def would_move_cause_check(self, move: Move, board: Board, king_color: Color) -> bool:
        # Simulate the move on the board and undo it afterwards
        moving_piece = board.get_piece(move.from_pos)
        captured_piece = board.get_piece(move.to_pos)

        if moving_piece is None:
            return True  # Invalid move

        # Temporarily execute the move
        board.remove_piece(move.from_pos)
        if captured_piece is not None:
            board.remove_piece(move.to_pos)
        board.place_piece(move.to_pos, moving_piece)

        # Check if king is in check after the move
        in_check = self.is_in_check(king_color, board)

        # Undo the move
        board.remove_piece(move.to_pos)
        board.place_piece(move.from_pos, moving_piece)
        if captured_piece is not None:
            board.place_piece(move.to_pos, captured_piece)

        return in_check

    def is_in_check(self, color: Color, board: Board) -> bool:
        king_pos = board.find_king(color)
        if king_pos.row == -1:
            return False  # King not found

        opponent_color = Color.BLACK if color == Color.WHITE else Color.WHITE
        opponent_pieces = board.get_all_pieces_of_color(opponent_color)

        for pos in opponent_pieces:
            piece = board.get_piece(pos)
            moves = piece.get_possible_moves(pos, board)
            for target_pos in moves:
                if target_pos == king_pos:
                    return True
        return False

    def is_checkmate(self, color: Color, board: Board) -> bool:
        if not self.is_in_check(color, board):
            return False

        pieces = board.get_all_pieces_of_color(color)
        for pos in pieces:
            piece = board.get_piece(pos)
            moves = piece.get_possible_moves(pos, board)

            for target_pos in moves:
                move = Move(pos, target_pos, piece, board.get_piece(target_pos))
                if self.is_valid_move(move, board):
                    return False  # Found a valid move, not checkmate
        return True

    def is_stalemate(self, color: Color, board: Board) -> bool:
        if self.is_in_check(color, board):
            return False

        pieces = board.get_all_pieces_of_color(color)
        for pos in pieces:
            piece = board.get_piece(pos)
            moves = piece.get_possible_moves(pos, board)

            for target_pos in moves:
                move = Move(pos, target_pos, piece, board.get_piece(target_pos))
                if self.is_valid_move(move, board):
                    return False  # Found a valid move, not stalemate
        return True


# Message class for chat functionality
class Message:

    def __init__(self, s_id: str, msg: str):
        self.__sender_id = s_id
        self.__content = msg
        self.__timestamp = int(time.time() * 1000)  # in milliseconds

    @property
    def sender_id(self) -> str:
        return self.__sender_id

    @property
    def content(self) -> str:
        return self.__content

    @property
    def timestamp(self) -> int:
        return self.__timestamp

    def __str__(self) -> str:
        return f"[{self.__sender_id}]: {self.__content}"


# Mediator Pattern - Interface
class ChatMediator(ABC):

    @abstractmethod
    def send_message(self, message: Message, user: "User") -> None:
        pass

    @abstractmethod
    def add_user(self, user: "User") -> None:
        pass

    @abstractmethod
    def remove_user(self, user: "User") -> None:
        pass


# Colleague interface for Mediator Pattern
class Colleague(ABC):

    def __init__(self):
        self._mediator: ChatMediator | None = None

    @abstractmethod
    def send(self, message: Message) -> None:
        pass

    @abstractmethod
    def receive(self, message: Message) -> None:
        pass

    @property
    def mediator(self) -> ChatMediator | None:
        return self._mediator

    @mediator.setter
    def mediator(self, med: ChatMediator) -> None:
        self._mediator = med


# User class now inheriting from Colleague for proper Mediator Pattern
class User(Colleague):

    def __init__(self, user_id: str, user_name: str):
        super().__init__()
        self.__id = user_id
        self.__name = user_name
        self.__score = 1000  # Starting score

    @property
    def id(self) -> str:
        return self.__id

    @property
    def name(self) -> str:
        return self.__name

    @property
    def score(self) -> int:
        return self.__score

    def increment_score(self, points: int) -> None:
        self.__score += points

    def decrement_score(self, points: int) -> None:
        self.__score -= points

    def __str__(self) -> str:
        return f"{self.__name} (Score: {self.__score})"

    # Implement Colleague interface
    def send(self, message: Message) -> None:
        if self._mediator is not None:
            self._mediator.send_message(message, self)

    def receive(self, message: Message) -> None:
        print(f"User {self.__name} received message from {message.sender_id}: {message.content}")


# Match class implementing Mediator Pattern
class Match(ChatMediator):

    def __init__(self, m_id: str, white: User, black: User):
        self.__match_id = m_id
        self.__white_player = white
        self.__black_player = black
        self.__board = Board()
        self.__rules: ChessRules = StandardChessRules()
        self.__current_turn = Color.WHITE
        self.__status = GameStatus.IN_PROGRESS
        self.__move_history: list[Move] = []
        self.__chat_history: list[Message] = []

        # Set mediator for both users
        self.__white_player.mediator = self
        self.__black_player.mediator = self

        print(
            f"Match started between {self.__white_player.name} (White) and "
            f"{self.__black_player.name} (Black)"
        )

    def make_move(self, from_pos: Position, to_pos: Position, player: User) -> bool:
        if self.__status != GameStatus.IN_PROGRESS:
            print("Game is not in progress!")
            return False

        player_color = self.get_player_color(player)
        if player_color != self.__current_turn:
            print("It's not your turn!")
            return False

        piece = self.__board.get_piece(from_pos)
        if piece is None or piece.color != player_color:
            print("Invalid piece selection!")
            return False

        move = Move(from_pos, to_pos, piece, self.__board.get_piece(to_pos))

        if not self.__rules.is_valid_move(move, self.__board):
            print("Invalid move!")
            return False

        # Execute move
        self.__board.move_piece(from_pos, to_pos)
        self.__move_history.append(move)

        print(
            f"{player.name} moved {piece.get_symbol()}"
            f" from {from_pos.to_chess_notation()} to {to_pos.to_chess_notation()}"
        )

        self.__board.display()

        # Check game end conditions
        opponent_color = Color.BLACK if self.__current_turn == Color.WHITE else Color.WHITE
        if self.__rules.is_checkmate(opponent_color, self.__board):
            self.end_game(player, "checkmate")
            return True
        elif self.__rules.is_stalemate(opponent_color, self.__board):
            self.end_game(player, "stalemate")
            return True
        else:
            self.__current_turn = opponent_color
            if self.__rules.is_in_check(opponent_color, self.__board):
                print(f"{self.get_player_by_color(opponent_color).name} is in check!")

        return True

    def quit_game(self, player: User) -> None:
        opponent = self.__black_player if player is self.__white_player else self.__white_player
        self.end_game(opponent, "quit")
        player.decrement_score(50)  # Penalty for quitting
        print(f"{player.name} quit the game. Score decreased by 50.")

    def end_game(self, winner: User | None, reason: str) -> None:
        self.__status = GameStatus.COMPLETED

        if winner is not None:
            loser = self.__black_player if winner is self.__white_player else self.__white_player
            winner.increment_score(30)
            loser.decrement_score(20)
            print(f"Game ended - {winner.name} wins by {reason}!")
            print(f"Score update: {winner.name} +30, {loser.name} -20")
        else:
            print(f"Game ended in {reason}! No score change.")

    def get_player_color(self, player: User) -> Color:
        return Color.WHITE if player is self.__white_player else Color.BLACK

    def get_player_by_color(self, color: Color) -> User:
        return self.__white_player if color == Color.WHITE else self.__black_player

    # Mediator Pattern implementation
    def send_message(self, message: Message, user: User) -> None:
        self.__chat_history.append(message)

        recipient = self.__black_player if user is self.__white_player else self.__white_player
        recipient.receive(message)
        print(f"Chat in match {self.__match_id} - {message.content}")

    def add_user(self, user: User) -> None:
        # Not applicable for chess match (always 2 users)
        pass

    def remove_user(self, user: User) -> None:
        self.quit_game(user)

    @property
    def match_id(self) -> str:
        return self.__match_id

    @property
    def status(self) -> GameStatus:
        return self.__status

    @property
    def white_player(self) -> User:
        return self.__white_player

    @property
    def black_player(self) -> User:
        return self.__black_player

    @property
    def board(self) -> Board:
        return self.__board


# Matching Strategy interface
class MatchingStrategy(ABC):

    @abstractmethod
    def find_match(self, user: User, waiting_users: list[User]) -> User | None:
        pass


# Score-based matching strategy
class ScoreBasedMatching(MatchingStrategy):

    def __init__(self, tolerance: int):
        self.__score_tolerance = tolerance

    def find_match(self, user: User, waiting_users: list[User]) -> User | None:
        best_match: User | None = None
        best_score_diff = float("inf")

        for waiting_user in waiting_users:
            if waiting_user.id != user.id:
                score_diff = abs(waiting_user.score - user.score)
                if score_diff <= self.__score_tolerance and score_diff < best_score_diff:
                    best_match = waiting_user
                    best_score_diff = score_diff
        return best_match


# Game Manager - Singleton Pattern
class GameManager:
    _instance: "GameManager | None" = None

    # Treated as private: always use get_instance().
    def __init__(self):
        self.__active_matches: dict[str, Match] = {}  # match_id --> Match
        self.__waiting_users: list[User] = []
        self.__matching_strategy: MatchingStrategy = ScoreBasedMatching(100)  # 100 points tolerance
        self.__match_counter = 0

    @classmethod
    def get_instance(cls) -> "GameManager":
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def request_match(self, user: User) -> None:
        print(f"{user.name} is looking for a match...")

        opponent = self.__matching_strategy.find_match(user, self.__waiting_users)

        if opponent is not None:
            # Remove opponent from waiting list
            self.__waiting_users.remove(opponent)

            self.__match_counter += 1
            match_id = f"MATCH_{self.__match_counter}"
            match = Match(match_id, user, opponent)
            self.__active_matches[match_id] = match

            print(f"Match found! {user.name} vs {opponent.name}")
            match.board.display()
        else:
            self.__waiting_users.append(user)
            print(f"{user.name} added to waiting list.")

    def make_move(self, match_id: str, from_pos: Position, to_pos: Position, player: User) -> None:
        if match_id in self.__active_matches:
            match = self.__active_matches[match_id]
            match.make_move(from_pos, to_pos, player)

            if match.status == GameStatus.COMPLETED:
                del self.__active_matches[match_id]
                print(f"Match {match_id} completed and removed from active matches.")

    def quit_match(self, match_id: str, player: User) -> None:
        if match_id in self.__active_matches:
            match = self.__active_matches[match_id]
            match.quit_game(player)
            del self.__active_matches[match_id]

    def send_chat_message(self, match_id: str, message: str, user: User) -> None:
        if match_id in self.__active_matches:
            match = self.__active_matches[match_id]
            msg = Message(user.id, message)
            match.send_message(msg, user)

    def get_match(self, match_id: str) -> Match | None:
        return self.__active_matches.get(match_id)

    def display_active_matches(self) -> None:
        print("\n=== Active Matches ===")
        for match in self.__active_matches.values():
            print(f"Match {match.match_id}: {match.white_player.name} vs {match.black_player.name}")
        print(f"Total active matches: {len(self.__active_matches)}")
        print(f"Users waiting: {len(self.__waiting_users)}")


# Util class for basic demo
class ChessSystemDemo:

    # Method to demonstrate Scholar's Mate (4-move checkmate)
    @staticmethod
    def demonstrate_scholars_mate() -> None:
        print("\n=== Scholar's Mate Demo (4-move checkmate) ===")

        aditya = User("DEMO_1", "Aditya")
        rohit = User("DEMO_2", "Rohit")

        demo_match = Match("DEMO_MATCH", aditya, rohit)
        demo_match.board.display()

        # Proper Scholar's Mate sequence with correct coordinates
        print("\nMove 1: White e2-e4")
        demo_match.make_move(Position(6, 4), Position(4, 4), aditya)  # e2-e4

        print("\nMove 1: Black e7-e5")
        demo_match.make_move(Position(1, 4), Position(3, 4), rohit)  # e7-e5

        print("\nMove 2: White Bf1-c4 (targeting f7)")
        demo_match.make_move(Position(7, 5), Position(4, 2), aditya)  # Bf1-c4

        print("\nMove 2: Black Nb8-c6 (developing)")
        demo_match.make_move(Position(0, 1), Position(2, 2), rohit)  # Nb8-c6

        print("\nMove 3: White Qd1-h5 (attacking f7 and h7)")
        demo_match.make_move(Position(7, 3), Position(3, 7), aditya)  # Qd1-h5 (row 3, col 7 = h5)

        print("\nMove 3: Black Ng8-f6?? (defending h7 but exposing f7)")
        demo_match.make_move(Position(0, 6), Position(2, 5), rohit)  # Ng8-f6

        print("\nMove 4: White Qh5xf7# (Checkmate!)")
        demo_match.make_move(Position(3, 7), Position(1, 5), aditya)  # Qh5xf7#

        if demo_match.status != GameStatus.COMPLETED:
            print("Note: Checkmate detection may need refinement for this position.")

        # Demonstrate chat functionality
        print("\n=== Testing Chat Functionality ===")
        aditya.send(Message(aditya.id, "Good game!"))
        rohit.send(Message(rohit.id, "Thanks, that was a quick one!"))


# Main Execution
def main():
    print("=== Chess System with Design Patterns Demo ===")

    # Test Scholar's Mate
    ChessSystemDemo.demonstrate_scholars_mate()

    # Demonstrate Game Manager functionality
    print("\n=== Game Manager Demo ===")
    gm = GameManager.get_instance()

    saurav = User("USER_1", "Saurav")
    manish = User("USER_2", "Manish")
    abhishek = User("USER_3", "Abishek")

    print(f"\nUsers: {saurav}, {manish}, {abhishek}")

    # Request matches
    gm.request_match(saurav)
    gm.request_match(manish)  # Should create a match
    gm.request_match(abhishek)  # Should go to waiting list

    gm.display_active_matches()


if __name__ == "__main__":
    main()
