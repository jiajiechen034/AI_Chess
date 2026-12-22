import chess

from evaluation import evaluate_board

def negamax(board, depth):
    if depth == 0 or board.is_game_over():
        if board.is_checkmate():
            return -10000
        return evaluate_board(board)
    best_score = float('-inf')
    for move in board.legal_moves:
        board.push(move)
        score = -negamax(board, depth - 1)
        board.pop()
        best_score = max(best_score, score)
    return best_score

def negamax_alphabeta(board, depth, alpha, beta):
    if depth == 0 or board.is_game_over():
        if board.is_checkmate():
            return -10000
        return evaluate_board(board)
    max_value = float('-inf')
    for move in board.legal_moves:
        board.push(move)
        score = -negamax_alphabeta(board, depth - 1, -beta, -alpha)
        board.pop()
        max_value = max(max_value, score)
        alpha = max(alpha, max_value)
        if alpha >= beta:
            break
    return max_value