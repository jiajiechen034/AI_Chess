import chess

from players import random_player, greedy_player

def play_game(white, black):
    board = chess.Board()
    while not board.is_game_over():
        print(board)
        if board.turn == chess.WHITE:
            white_move = white(board)
            board.push(white_move)
            print(f'WHITE plays {white_move}')
        else:
            black_move = black(board)
            board.push(black_move)
            print(f'BLACK plays {black_move}')
    print(board)
    return board.result()

if __name__ == '__main__':
    print(play_game(random_player, greedy_player))