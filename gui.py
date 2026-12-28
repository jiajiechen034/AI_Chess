import pygame
import io
import chess
import chess.svg

SIZE = 80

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

def main():
    pygame.init()
    screen = pygame.display.set_mode((8 * SIZE, 8 * SIZE))
    board = chess.Board()
    running = True
    images = {}
    selected = None
    for symbol in 'PNBRQKpnbrqk':
        piece = chess.Piece.from_symbol(symbol)
        svg = chess.svg.piece(piece, SIZE)
        images[symbol] = pygame.image.load(io.BytesIO(svg.encode()))
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos 
                square = get_square(x, y)
                if selected is None:
                    if board.color_at(square) == board.turn:
                        selected = square
                else:
                    move = chess.Move(selected, square)
                    if move in board.legal_moves:
                        board.push(move)
                    selected = None
        draw_board(screen, board, images)
        pygame.display.flip()
    pygame.quit()

if __name__ == '__main__':
    main()