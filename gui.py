import pygame
import io
import chess
import chess.svg

SIZE = 80

def draw_board(screen, board, images):
    for square in chess.SQUARES:
        col = chess.square_file(square)
        row = chess.square_rank(square)
        color = '#fdfdfd' if (row + col) % 2 == 0 else '#a5a5a5'
        x = SIZE * col
        y = SIZE * (7-row)
        pygame.draw.rect(screen, color, (x, y, SIZE, SIZE))
        piece = board.piece_at(square)
        if piece is not None:
            image = images[piece.symbol()]
            screen.blit(image, (x, y))

def main():
    pygame.init()
    screen = pygame.display.set_mode(8 * SIZE, 8 * SIZE)
    board = chess.Board()
    running = True
    images = {}
    for symbol in 'PNBRQKpnbrqk':
        piece = chess.Piece.from_symbol(symbol)
        svg = chess.svg.piece(piece, SIZE)
        images[symbol] = pygame.image.load(io.BytesIO(svg.encode()))
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        draw_board(screen, board, images)
        pygame.display.flip()
    pygame.quit()

if __name__ == '__main__':
    main()