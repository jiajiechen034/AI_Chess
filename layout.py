import chess

SIZE = 80

def get_square(x, y):
    col = x // SIZE
    row = 7 - (y // SIZE)
    return chess.square(col, row)

def get_position(square):
    col = chess.square_file(square)
    row = chess.square_rank(square)
    x = SIZE * col
    y = SIZE * (7-row)
    return x, y