# tiny-checkers-akew

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/TuanAkew/tiny-checkers-akew/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/TuanAkew/tiny-checkers-akew/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4 KB of Python: 64-square bitboards, a fixed-node alpha-beta search with principal-variation search, strong late-move reduction, futility pruning, a transposition table, killer/history ordering and incremental piece-square evaluation. It models the 40-ply no-capture draw inside the search and sizes its node budget by piece count so a trial stays well inside its clock, playing the house ladder on make.fun. Deterministic — no clock, no unseeded randomness.

## Run it

```sh
python3 main.py
```

---

Entered on [make.fun](https://make.fun/?ref=z3g1zh14&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards
