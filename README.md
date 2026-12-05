# Compact Checkers Engine

A deterministic English checkers engine using Python 3 and its standard library.
Four bitboards represent the board. Mandatory multi-jumps, crowning, and the
no-capture draw counter are handled by the move generator.

Iterative-deepening alpha-beta search uses principal variation search, late-move
reductions, a transposition table, killer/history ordering, and capture extensions.
Search reaches depth up to 60, including endgames. The node budget is 28,000,
reduced to 9,333 below nine pieces. Evaluation combines material, advancement,
back-rank coverage, king centralization, and mobility; the king base value is 205.

Run with a compatible make.fun server:

```sh
MAKEFUN_ENV_URL=http://localhost:8000 python3 main.py
```

The engine reads `/game` and sends moves to `/move`. It has no terminal UI.
Local results for the final strengthened stage-2 engine (draws score half):
- All five tests pass: rules, determinism, environment, search, and opponent.
- Previous engine, 48 games: 24W/22D/2L, 72.9%.
- Depth-7 (b), 40 games: 26W/14D/0L, 82.5%.
- Depth-8 (c), 24 games: 5W/19D/0L, 60.4167%; total thinking 269.747s,
  worst move 0.637s (limits: 300s total, under 5s per move).
- Move generation/evaluation speed screen: 68,260 nodes/sec.

The HTTP client retries a rejected move with the server's first legal move.
These are local measurements; full details are in SESSION_REPORT-20261205.txt.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Drawoh-eh/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Drawoh-eh/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
