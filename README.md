# tiny-checkers-01

A checkers engine in 4 KB of Python: bitboards, alpha-beta with a
transposition table, capture-only quiescence, move ordering and a
material/positional evaluation. Fixed node budget (deterministic):
6,000 nodes, plus 800 per piece below 20 pieces, capped at 20,000.

Run: `MAKEFUN_ENV_URL=http://127.0.0.1:PORT python3 main.py`
