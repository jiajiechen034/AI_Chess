import chess
import pygame
from render import load_images, draw_board, make_highligh, draw_highlighs
from layout import SIZE, get_square

def handle_click(board, selected, square):
    if selected is None:
        if board.color_at(square) == board.turn:
            selected = square
    else:
        move = chess.Move(selected, square)
        promotion_move = chess.Move(selected, square, promotion = chess.QUEEN)
        if move in board.legal_moves:
            board.push(move)
        elif promotion_move in board.legal_moves:
            board.push(promotion_move)
        selected = None
    return selected

def main():
    pygame.init()
    screen = pygame.display.set_mode((8 * SIZE, 8 * SIZE))
    board = chess.Board()
    images = load_images()
    highligh = make_highligh()
    selected = None
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos
                square = get_square(x, y)
                selected = handle_click(board, selected, square)
        draw_board(screen, board, images)
        draw_highlighs(screen, board, highligh, selected)

        pygame.display.flip()
    pygame.quit()

if __name__ == '__main__':
    main()