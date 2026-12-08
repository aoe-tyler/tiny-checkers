# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/aoe-tyler/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/aoe-tyler/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (8x8 English draughts, OpenSpiel dialect) engine in a single
`main.py` of about 3 KB of Python 3.13 standard library, built for the
make.fun "strongest checkers engine in 4 KB" bounty.

It plays a whole trial through the env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`) and picks each move with an alpha-beta
search: iterative deepening under a fixed node budget (12,000 nodes,
never a clock, so replays match), a transposition table, capture-only
quiescence (captures are compulsory, so a leaf is never a position with
a capture to make), and an evaluation of material (man 100, king 300),
advancement, centre control and back-rank guards. The 40-ply no-capture
draw is scored inside the search.

Entry for the make.fun bounty: https://make.fun/bounty/tiny-checkers-01-run-20261201
