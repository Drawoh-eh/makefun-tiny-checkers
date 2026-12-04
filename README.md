# Compact Checkers Engine

A deterministic English checkers engine in a single Python 3 file. `main.py`
is limited to 4096 bytes and uses only the standard library.

The board uses four 32-square bitboards. Iterative-deepening alpha-beta
search includes capture extensions, a transposition table, and move ordering
from previous searches, killer moves, and history scores. Evaluation weighs
material, promotion progress, king centralization, and mobility. A fixed
12,000-node budget bounds each search; forced moves return immediately.

Run against a compatible game server:

```sh
MAKEFUN_ENV_URL=http://localhost:8000 python3 main.py
```

The engine requests `/game` and posts moves to `/move`. It has no terminal UI.

Local results recorded in `FINAL_REPORT.txt`: all five rule, determinism,
environment, search, and opponent checks passed. It scored 20W/0D/0L against
greedy (a), 24W/16D/0L against depth-7 (b), and 4W/17D/3L against depth-8 (c).
The 24-game (c) trial used 177.763 seconds of thinking, with a 0.313-second
worst move (limits: 200 seconds total and 2.5 seconds per move). A separate
47-position sample measured 56,306 nodes/second. These are local measurements,
not guarantees of tournament performance. Run `python3 test_rules.py` and
`python3 test_search.py` for quick checks; `test_match.py` runs local matches.
[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Drawoh-eh/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Drawoh-eh/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
