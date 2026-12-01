# Tiny Checkers

A checkers engine in 4 KB of Python for the Make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026".

[![Make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/itslanaa/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/itslanaa/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

English draughts in the OpenSpiel dialect, in a single `main.py` of at most
4,096 bytes using only the Python standard library. Bitboard move generation,
alpha-beta search with iterative deepening to a fixed node budget, capture
quiescence, a transposition table, and a material plus piece-square evaluation.
Fully deterministic: fixed node counts, no clock, no unseeded randomness, so
every trial replays move for move.
