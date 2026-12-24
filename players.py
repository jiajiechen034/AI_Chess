import random

from evaluation import evaluate_board
from search import negamax, negamax_alphabeta

def human_player(board):
    while True:
        move = input('Your move: ')
        try:
            return board.parse_san(move)
        except ValueError:
            print('Invalid move. Please try again.')

def random_player(board):
    possible_moves = list(board.legal_moves)
    computer_move = random.choice(possible_moves)
    return computer_move

def greedy_player(board):
    best_move_list = []
    best_score = float('-inf')
    for move in board.legal_moves:
        board.push(move)
        score = -evaluate_board(board)
        board.pop()
        if score > best_score:
            best_move_list = []
            best_score = score
            best_move_list.append(move)
        elif score == best_score:
            best_move_list.append(move)
    return random.choice(best_move_list)

def negamax_player(board):
    depth = 3
    possible_move_list = []
    best_score = float('-inf')
    for move in board.legal_moves:
        board.push(move)
        score = -negamax(board, depth - 1)
        board.pop()
        if score > best_score:
            possible_move_list = []
            best_score = score
            possible_move_list.append(move)
        elif score == best_score:
            possible_move_list.append(move)
    return random.choice(possible_move_list)

def negamax_alphabeta_player(board):
    depth = 3
    possible_move_list = []
    best_score = float('-inf')
    for move in board.legal_moves:
        board.push(move)
        score = -negamax_alphabeta(board, depth - 1, float('-inf'), float('inf'))
        board.pop()
        if score > best_score:
            possible_move_list = []
            best_score = score
            possible_move_list.append(move)
        elif score == best_score:
            possible_move_list.append(move)
    return random.choice(possible_move_list)