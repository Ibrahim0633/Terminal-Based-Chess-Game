"""Chess piece classes with encapsulated state."""


class Piece:
    def __init__(self, color, position):
        if color not in ("White", "Black"):
            raise ValueError("color must be 'White' or 'Black'")
        self.__color = color
        self.__position = position

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, value):
        if value not in ("White", "Black"):
            raise ValueError("color must be 'White' or 'Black'")
        self.__color = value

    @property
    def position(self):
        return self.__position

    @position.setter
    def position(self, value):
        if (not isinstance(value, tuple) or len(value) != 2
                or any(not isinstance(part, int) or not 0 <= part < 8 for part in value)):
            raise ValueError("position must be a board coordinate tuple")
        self.__position = value

class Pawn(Piece):
    __symbol = "p"

    @property
    def symbol(self):
        return self.__symbol.upper() if self.color == "White" else self.__symbol


class Rook(Piece):
    __symbol = "r"

    @property
    def symbol(self):
        return self.__symbol.upper() if self.color == "White" else self.__symbol


class Knight(Piece):
    __symbol = "n"

    @property
    def symbol(self):
        return self.__symbol.upper() if self.color == "White" else self.__symbol


class Bishop(Piece):
    __symbol = "b"

    @property
    def symbol(self):
        return self.__symbol.upper() if self.color == "White" else self.__symbol


class Queen(Piece):
    __symbol = "q"

    @property
    def symbol(self):
        return self.__symbol.upper() if self.color == "White" else self.__symbol


class King(Piece):
    __symbol = "k"

    @property
    def symbol(self):
        return self.__symbol.upper() if self.color == "White" else self.__symbol
