import chess
import random

piece_values = {
        chess.PAWN: 1,
        chess.KNIGHT: 3,
        chess.BISHOP: 3,
        chess.ROOK: 5,
        chess.QUEEN: 9,
        chess.KING: 0
    }

def evaluate_board(board):
    score = 0
    for square in chess.SQUARES:
        piece = board.piece_at(square)
        if piece is not None:
            value = piece_values[piece.piece_type]
            if piece.color == chess.BLACK:
                score += value
            else:
                score -= value
    return score

def random_player(board):
    possible_moves = list(board.legal_moves)
    computer_move = random.choice(possible_moves)
    return computer_move

def greedy_player(board):
    best_move_list = []
    best_score = float('-inf')
    for move in board.legal_moves:
        board.push(move)
        score = evaluate_board(board)
        board.pop()
        if score > best_score:
            best_move_list = []
            best_score = score
            best_move_list.append(move)
        elif score == best_score:
            best_move_list.append(move)
    return random.choice(best_move_list)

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

def minimax_player(board):
    depth = 3
    possible_move_list = []
    best_score = float('-inf')
    for move in board.legal_moves:
        board.push(move)
        score = minimax(board, depth - 1)
        board.pop()
        if score > best_score:
            possible_move_list = []
            best_score = score
            possible_move_list.append(move)
        elif score == best_score:
            possible_move_list.append(move)
    return random.choice(possible_move_list)

def alphabeta_player(board):
    depth = 3
    possible_move_list = []
    best_score = float('-inf')
    for move in board.legal_moves:
        board.push(move)
        score = alphabeta(board, depth - 1, float('-inf'), float('inf'))
        board.pop()
        if score > best_score:
            possible_move_list = []
            best_score = score
            possible_move_list.append(move)
        elif score == best_score:
            possible_move_list.append(move)
    return random.choice(possible_move_list)

if __name__ == "__main__":
    board = chess.Board()

    while not board.is_game_over():
        print(board)
        if board.turn == chess.WHITE:
            playerMove = input('Your move: ')
            try:
                board.push_san(playerMove)
            except ValueError:
                print("Invalid move. Please try again.")
        else:
            move = minimax_player(board)
            board.push(move)
            print(f"Computer plays: {move}")
    print(board) 
    print(board.result())