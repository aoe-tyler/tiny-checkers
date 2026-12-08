# tiny-checkers

A checkers (8x8 English draughts, OpenSpiel dialect) engine in a single
`main.py` of about 3 KB of Python 3.13 standard library, built for the
make.fun "strongest checkers engine in 4 KB" bounty.

It plays a whole trial through the env at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`) and picks each move with an alpha-beta
search: iterative deepening under a fixed node budget (12,000 nodes,
never a clock, so replays match), a transposition table, capture-only
quiescence (captures are compulsory, so a leaf is never a position with
a capture to make), and an evaluation of material (man 100, king 290),
advancement, centre control and back-rank guards. The 40-ply no-capture
draw is scored inside the search.
