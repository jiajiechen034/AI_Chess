import chess

from players import minimax_player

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