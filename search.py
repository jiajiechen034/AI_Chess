import chess

from evaluation import evaluate_board

def minimax(board, depth):
    if depth == 0 or board.is_game_over():
        if board.is_checkmate():
            if board.turn == chess.WHITE:
                return 10000
            else:
                return -10000
        return evaluate_board(board)
    if board.turn == chess.BLACK:
        max_value = float('-inf')
        for move in board.legal_moves:
            board.push(move)
            score = minimax(board, depth - 1)
            board.pop()
            max_value = max(max_value, score)
        return max_value
    else:
        min_value = float('inf')
        for move in board.legal_moves:
            board.push(move)
            score = minimax(board, depth - 1)
            board.pop()
            min_value = min(min_value, score)
        return min_value

def alphabeta(board, depth, alpha, beta):
    if depth == 0 or board.is_game_over():
        if board.is_checkmate():
            if board.turn == chess.WHITE:
                return 10000
            else:
                return -10000
        return evaluate_board(board)
    if board.turn == chess.BLACK:
        max_value = float('-inf')
        for move in board.legal_moves:
            board.push(move)
            score = alphabeta(board, depth - 1, alpha, beta)
            board.pop()
            max_value = max(max_value, score)
            alpha = max(alpha, max_value)
            if alpha >= beta:
                break
        return max_value
    else:
        min_value = float('inf')
        for move in board.legal_moves:
            board.push(move)
            score = alphabeta(board, depth - 1, alpha, beta)
            board.pop()
            min_value = min(min_value, score)
            beta = min(beta, min_value)
            if alpha >= beta:
                break
        return min_value
