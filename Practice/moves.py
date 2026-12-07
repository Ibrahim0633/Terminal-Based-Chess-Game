"""Move validation for the terminal chess game."""

from pieces import Bishop, King, Knight, Pawn, Queen, Rook


def _inside_board(row, col):
    return 0 <= row < 8 and 0 <= col < 8


def _path_is_clear(board, start, end):
    row_step = (end[0] > start[0]) - (end[0] < start[0])
    col_step = (end[1] > start[1]) - (end[1] < start[1])
    row, col = start[0] + row_step, start[1] + col_step
    while (row, col) != end:
        if board.piece_at((row, col)) is not None:
            return False
        row += row_step
        col += col_step
    return True


def _matches_piece_rule(piece, board, start, end, target):
    row_delta = end[0] - start[0]
    col_delta = end[1] - start[1]

    if isinstance(piece, Pawn):
        direction = -1 if piece.color == "White" else 1
        start_row = 6 if piece.color == "White" else 1
        if col_delta == 0 and target is None:
            if row_delta == direction:
                return True
            if (start[0] == start_row and row_delta == 2 * direction
                    and board.piece_at((start[0] + direction, start[1])) is None):
                return True
        return abs(col_delta) == 1 and row_delta == direction and target is not None

    if isinstance(piece, Knight):
        return (abs(row_delta), abs(col_delta)) in ((1, 2), (2, 1))
    if isinstance(piece, King):
        return max(abs(row_delta), abs(col_delta)) == 1

    diagonal = abs(row_delta) == abs(col_delta) and row_delta != 0
    straight = (row_delta == 0) != (col_delta == 0)
    if isinstance(piece, Bishop):
        return diagonal and _path_is_clear(board, start, end)
    if isinstance(piece, Rook):
        return straight and _path_is_clear(board, start, end)
    if isinstance(piece, Queen):
        return (diagonal or straight) and _path_is_clear(board, start, end)
    return False


def is_valid_move(board, start, end, turn):
    """Return whether a move follows piece movement and capture rules."""
    if not (_inside_board(*start) and _inside_board(*end)) or start == end:
        return False

    piece = board.piece_at(start)
    target = board.piece_at(end)
    if piece is None or piece.color != turn:
        return False
    if target is not None and target.color == turn:
        return False
    return _matches_piece_rule(piece, board, start, end, target)
