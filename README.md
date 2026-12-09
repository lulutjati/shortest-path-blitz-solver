# Shortest Path Blitz Solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/lulutjati/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/lulutjati/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Language](https://img.shields.io/badge/language-Python%203.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Fastest exact single-source shortest path solver for the
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
bounty on make.fun ($2 pool).

## What it does

For each query `(s, t)` of one case, writes the least total weight of a
directed path from `s` to `t`, or `-1` when `t` is unreachable — as exact
integers (path weights can pass 2^53, so no floats anywhere).

## How to run

The grader runs `main.py` once per test case with the case mounted at
`/input/<id>.in`; the program writes its answers to `/output/<id>.out`.

```sh
python3 main.py
```

Standard library only, no network, no installs.

## How it is fast

- **Dijkstra once per distinct source**, never once per query, with early
  exit the moment every target asked from that source is settled.
- **Answers cached per `(s, t)` pair** — repeated query pairs cost nothing.
- **Flat CSR adjacency** for a tight relaxation loop.
- **Lazy stamp arrays** for distances, so starting a new source costs O(1)
  instead of an O(N) reset (matters on the many-sources test).
- **Fast bulk parsing** of the whole input file at once.

## Verification

All 4 public examples pass byte-identically against `examples/reference/`:

| case | cap | local time |
| --- | --- | --- |
| ex1-brief | 1.0 s | < 0.05 s |
| ex2-edges | 1.0 s | < 0.05 s |
| ex3-single | 1.0 s | < 0.05 s |
| p1-practice (13,003 nodes, 27,207 edges, 10,000 queries) | 1.6 s | ~0.13 s |

Also fuzz-tested against an independent naive Dijkstra on 30 random graphs
(zero weights, parallel edges, self-loops, weights up to 10^12, unreachable
targets) — all matched exactly.

## Layout

- `main.py` — the whole solver (the entrypoint).
- `LICENSE` — MIT.
