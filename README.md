# Tiny Checkers

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Practice rank](https://make.fun/badge/tiny-checkers-01-run-20261201/qingwaUU/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/qingwaUU/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A deterministic English draughts engine for Python 3.13 and the make.fun checkers environment. Bitboard move generation with full multi-jump sequences, compulsory captures and both draw limits; iterative deepening alpha-beta search with a transposition table, capture extensions and a fixed per-game node budget (640,000 nodes, at most 21,000 per move).

Verified: official kit grade-local over 3 practice trials averages **1,161 Elo** (1,201 / 1,133 / 1,149), all three trials replayed deterministically, zero time losses (thinking 224 / 185 / 160 s of the 360 s trial clock). Move generation was checked independently against a from-scratch coordinate implementation on 55,646 positions with zero mismatches.

Run `python3.13 main.py` with `MAKEFUN_ENV_URL` set by the harness.
