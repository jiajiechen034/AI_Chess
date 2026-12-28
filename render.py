import io
import chess
import chess.svg
import pygame

SIZE = 80

def load_images():
    images = {}
    for symbol in 'PNBRQKpnbrqk':
        piece = chess.Piece.from_symbol(symbol)
        svg = chess.svg.piece(piece, SIZE)
        images[symbol] = pygame.image.load(io.BytesIO(svg.encode()))
    return images

def draw_board(screen, board, images):
    for square in chess.SQUARES:
        col = chess.square_file(square)
        row = chess.square_rank(square)
        color = '#a5a5a5' if (row + col) % 2 == 0 else '#fdfdfd'
        x = SIZE * col
        y = SIZE * (7-row)
        pygame.draw.rect(screen, color, (x, y, SIZE, SIZE))
        piece = board.piece_at(square)
        if piece is not None:
            image = images[piece.symbol()]
            screen.blit(image, (x, y))

def get_square(x, y):
    col = x // SIZE
    row = 7 - (y // SIZE)
    return chess.square(col, row)