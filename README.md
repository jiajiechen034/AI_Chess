# AI Chess Engine

A chess game where you play against computer opponents built with different AI techniques. The goal of the project is to build several kinds of game-playing AI, from simple baselines to classical search and, later, machine learning, and compare how they play.

## The AI opponents
- Random: picks any legal move
- Greedy: tries every move and picks the one that scores the most points
- Negamax: looks a few moves ahead and assumes opponent plays their best move
- Negamax with Alpha-beta: gives the same answers as minimax, but skips branches using alpha-beta pruning

## How to run it:
You need Python 3
```
git clone https://github.com/jiajiechen034/AI_Chess.git
cd AI_Chess
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```
