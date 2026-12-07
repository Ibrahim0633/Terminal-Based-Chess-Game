"""A simple terminal chess game."""

from moves import is_valid_move
from pieces import Bishop, King, Knight, Pawn, Queen, Rook


class Board:
    def __init__(self):
        self.__squares = [[None for _ in range(8)] for _ in range(8)]
        self._set_up_pieces()

    @property
    def squares(self):
        """Read-only snapshot of the board."""
        return tuple(tuple(row) for row in self.__squares)

    def piece_at(self, position):
        row, col = position
        return self.__squares[row][col]

    def move_piece(self, start, end):
        piece = self.piece_at(start)
        self.__squares[end[0]][end[1]] = piece
        self.__squares[start[0]][start[1]] = None
        piece.position = end

    def _set_up_pieces(self):
        back_rank = (Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook)
        for col, piece_type in enumerate(back_rank):
            self.__squares[0][col] = piece_type("Black", (0, col))
            self.__squares[1][col] = Pawn("Black", (1, col))
            self.__squares[6][col] = Pawn("White", (6, col))
            self.__squares[7][col] = piece_type("White", (7, col))

    def print(self):
        print("\n    a   b   c   d   e   f   g   h")
        print("  +---------------------------------+  BLACK")
        for row_index, row in enumerate(self.__squares):
            label = 8 - row_index
            cells = "".join(f" {piece.symbol if piece else '.'} |" for piece in row)
            print(f"{label} |{cells} {label}")
            print("  +---------------------------------+")
        print("    a   b   c   d   e   f   g   h    WHITE\n")


class ChessGame:
    def __init__(self):
        self.__board = Board()
        self.__turn = "White"
        self.__is_running = True

    @property
    def board(self):
        return self.__board

    @property
    def turn(self):
        return self.__turn

    @turn.setter
    def turn(self, value):
        if value not in ("White", "Black"):
            raise ValueError("turn must be 'White' or 'Black'")
        self.__turn = value

    @property
    def is_running(self):
        return self.__is_running

    def play(self):
        print("=== TERMINAL CHESS ===")
        print("Enter moves like 'e2 e4'. Type 'leave' to forfeit or 'exit' to quit.\n")
        while self.__is_running:
            self.board.print()
            print(f"Turn: {self.turn}")
            move_input = input("Enter move (e.g. e2 e4): ").strip()

            if move_input.lower() == "exit":
                print("Exiting game.")
                self.__is_running = False
            elif move_input.lower() == "leave":
                winner = "Black" if self.turn == "White" else "White"
                print(f"\n{self.turn} has left the match. {winner} wins by forfeit!")
                self.__is_running = False
            else:
                coordinates = move_input.split()
                if len(coordinates) != 2:
                    print("Invalid format! Use two coordinates, e.g. 'e2 e4'.")
                    continue
                start, end = map(parse_coordinate, coordinates)
                if start is None or end is None:
                    print("Invalid coordinates! Use squares from a1 to h8.")
                    continue
                if not is_valid_move(self.board, start, end, self.turn):
                    print("Invalid move, try again.")
                    continue
                self.board.move_piece(start, end)
                self.turn = "Black" if self.turn == "White" else "White"


def parse_coordinate(coordinate):
    if len(coordinate) != 2 or coordinate[0].lower() not in "abcdefgh":
        return None
    if coordinate[1] not in "12345678":
        return None
    col = ord(coordinate[0].lower()) - ord("a")
    row = 8 - int(coordinate[1])
    return row, col


if __name__ == "__main__":
    ChessGame().play()
