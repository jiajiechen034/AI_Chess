import time

import chess

from game import (
    alphabeta,
    alphabeta_player,
    greedy_player,
    minimax,
    minimax_player,
    random_player,
)
 
RUNS = 3
INF = float("inf")
 
BAIT_FEN = "6k1/4q3/8/8/4P3/3P4/8/6K1 b - - 0 1"   # Qxe4 is a trap (dxe4)
MATE_FEN = "r5k1/8/8/8/8/8/5PPP/6K1 b - - 0 1"     # Ra1 is checkmate
 
 
def after_e4():
    """Starting position after 1.e4, so it's Black's turn."""
    board = chess.Board()
    board.push_san("e4")
    return board
 
 
def show_choices(name, player, board, runs=RUNS):
    """Ask a player for a move several times and print what it picks."""
    for _ in range(runs):
        move = player(board)
        print(f"  {name:<10} picks: {board.san(move)}")
 
 
def timed(func, *args):
    """Run func(*args) and return (result, seconds taken)."""
    start = time.time()
    result = func(*args)
    return result, time.time() - start
 
 
# Test 1: bait. Greedy should take it; minimax and alpha-beta should not.
print("=== Test 1: bait (Qxe4 is a trap) ===")
bait = chess.Board(BAIT_FEN)
print(bait)
show_choices("Greedy", greedy_player, bait)
show_choices("Minimax", minimax_player, bait)
show_choices("AlphaBeta", alphabeta_player, bait)
print()
 
# Test 2: mate in one. Both search players should play Ra1# every time.
print("=== Test 2: mate in one (Ra1#) ===")
mate = chess.Board(MATE_FEN)
print(mate)
show_choices("Minimax", minimax_player, mate)
show_choices("AlphaBeta", alphabeta_player, mate)
print()
 
# Test 3: correctness. Alpha-beta must return exactly the same score as minimax.
print("=== Test 3: alpha-beta gives the same score as minimax (depth 3) ===")
positions = {
    "bait": chess.Board(BAIT_FEN),
    "mate": chess.Board(MATE_FEN),
    "after e4": after_e4(),
}
all_match = True
for name, board in positions.items():
    mm = minimax(board, 3)
    ab = alphabeta(board, 3, -INF, INF)
    ok = mm == ab
    all_match = all_match and ok
    print(f"  {name:<9} minimax={mm:<6} alphabeta={ab:<6} {'OK' if ok else 'MISMATCH!'}")
print("  PASS" if all_match else "  FAIL: alpha-beta has a bug")
print()
 
# Test 4: speed. Time the raw search at increasing depths from the same position.
print("=== Test 4: search time by depth (after 1.e4) ===")
print(f"  {'depth':<6} {'minimax':>9} {'alphabeta':>10} {'speedup':>8}")
for depth in [2, 3, 4]:
    board = after_e4()
    _, t_mm = timed(minimax, board, depth)
    _, t_ab = timed(alphabeta, board, depth, -INF, INF)
    speedup = t_mm / t_ab if t_ab > 0 else float("nan")
    print(f"  {depth:<6} {t_mm:>8.2f}s {t_ab:>9.2f}s {speedup:>7.1f}x")
 