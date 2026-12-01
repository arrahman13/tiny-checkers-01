# Tiny Checkers: a 4 KB checkers engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/arrahman13/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/arrahman13/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A strong, compact checkers engine (8x8 English draughts, OpenSpiel dialect)
in under 4,096 bytes of Python, built for the
[make.fun tiny-checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: bitboard move generation with full
capture sequences, negamax alpha-beta with a transposition table,
iterative deepening to a fixed node budget, quiescence through forced
captures, and move ordering (TT move, captures by victim value,
crowning, killers, history). Evaluation is material (man 100, king 170)
plus piece-square terms and an endgame trade term. The search is fully
deterministic: fixed node budget, never a clock, no unseeded randomness,
so every trial replays byte-identically.

## The lifecycle

1. `POST /game {}` serves the game in play (the first call starts it).
2. While its `status` is `your_move`, send one of its `legal_moves` with
   `POST /move {"game": n, "move": "c3d4"}`; the house answers with its
   own move in the same answer.
3. Once the game is `over`, `POST /game {}` again starts the next one.
4. When `/game` answers `{"status": "done"}`, the trial is over: exit.

## The size rule

- `main.py` is the whole engine: at most 4,096 bytes as committed,
  Python 3.13, standard library only.
- The whole repository is at most 8,192 bytes, no file over 4,096.
- Search to a fixed node count, never a clock.
