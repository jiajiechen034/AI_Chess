import io
import chess
import chess.svg
import pygame
from layout import get_position, SIZE

def load_images():
    images = {}
    for symbol in 'PNBRQKpnbrqk':
        piece = chess.Piece.from_symbol(symbol)
        svg = chess.svg.piece(piece, SIZE)
        images[symbol] = pygame.image.load(io.BytesIO(svg.encode()))
    return images

def make_highligh():
    surface = pygame.Surface((SIZE, SIZE), pygame.SRCALPHA)
    surface.fill((255, 220, 0, 110))
    return surface

def draw_highligh(screen, highligh, square):
    x, y = get_position(square)
    screen.blit(highligh, (x, y))

def draw_highlighs(screen, board, highligh, selected):
    if selected is not None:
        for move in board.legal_moves:
            if move.from_square == selected:
                draw_highligh(screen, highligh, move.to_square)

def draw_board(screen, board, images):
    for square in chess.SQUARES:
        col = chess.square_file(square)
        row = chess.square_rank(square)
        color = '#a5a5a5' if (row + col) % 2 == 0 else '#fdfdfd'
        x, y = get_position(square)
        pygame.draw.rect(screen, color, (x, y, SIZE, SIZE))
        piece = board.piece_at(square)
        if piece is not None:
            image = images[piece.symbol()]
            screen.blit(image, (x, y))