import chess
import pygame
from render import SIZE, load_images, draw_board, get_square

def main():
    pygame.init()
    screen = pygame.display.set_mode((8 * SIZE, 8 * SIZE))
    board = chess.Board()
    images = load_images()
    selected = None
    running = True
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