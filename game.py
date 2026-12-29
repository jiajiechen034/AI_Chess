import chess

from players import random_player, greedy_player, negamax_alphabeta_player, negamax_player

def play_game(white, black, show=False):
    board = chess.Board()
    while not board.is_game_over():
        if board.turn == chess.WHITE:
            name = 'WHITE'
            move = white(board)
            board.push(move)
        else:
            name = 'BLACK'
            move = black(board)
            board.push(move)
        if show:
            print(f'{name}: {move}')
            print(board)
    return board.result()

def run_tournament(white, black , count):
    white_wins = 0
    black_wins = 0
    draws = 0
    for _ in range(count):
        result = play_game(white, black)
        if result == '1-0':
            white_wins+=1
        elif result == '0-1':
            black_wins+=1
        else:
            draws+=1
    print(f'WHITE: {white_wins}\tBLACK: {black_wins}\t DRAW:{draws}')

if __name__ == '__main__':
    run_tournament(greedy_player, greedy_player, 10)