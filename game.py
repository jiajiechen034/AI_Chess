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
    best_move = None
    best_score = float('-inf')
    for move in board.legal_moves:
        board.push(move)
        score = evaluate_board(board)
        board.pop()
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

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
        move = random_player(board)
        board.push(move)
        print(f"Computer plays: {move}")
print(board) 
print(board.result())