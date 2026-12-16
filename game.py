import chess

IS_OVER = False;
board = chess.Board()

while not IS_OVER:
    playerMove = input()
    board.push_san(playerMove)
    print(board)