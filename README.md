# Tiny Checkers

A checkers engine in 4 KB of Python, built for the Make.fun bounty "The strongest checkers engine in 4 KB of Python, 1 December 2026".

[![Make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/itslanaa/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/itslanaa/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

English draughts, OpenSpiel dialect, in a single `main.py` of at most 4,096 bytes, standard library only. Bitboards generate the moves; alpha-beta with iterative deepening runs to a fixed node budget, with capture quiescence, a transposition table, and material plus piece-square evaluation. Deterministic throughout: fixed node counts, no clock, no unseeded randomness, so a trial replays move for move.
