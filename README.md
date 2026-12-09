# shortest-path-blitz-2c8a95d6

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Totoiswanto23/shortest-path-blitz-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Totoiswanto23/shortest-path-blitz-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A Python 3.13 program that answers single-source shortest path queries on large sparse directed graphs with non-negative integer edge weights. One Dijkstra run per distinct query source, stopping as soon as every target asked from that source is settled.

## Run it

```sh
python3 main.py < case.in
```

Grading runs it as `main.py` at the repository root: it reads the case from `/input/<id>.in` and writes the answers to `/output/<id>.out`. With no `/input/*.in` file present it reads stdin and writes stdout instead, so local testing works the same way.

## Input / output

Input (one case): `N M Q`, then `M` lines `u v w` (directed edge u → v of weight w), then `Q` lines `s t` (query). Nodes are numbered **0 to N-1** (confirmed by the kit's examples and RULES.txt — the brief itself does not state it). Output: one line per query, the least total weight from `s` to `t`, or `-1` when unreachable; `s == t` answers `0`. Answers are exact integers (they can pass 2^53).

## How it is fast

- Queries grouped by source: one Dijkstra per distinct source, never one per query; repeated pairs are answered from the same run.
- Early stop: a run ends the moment its source's last asked target is settled.
- Distance/seen arrays are reused across sources with an integer stamp — no O(N) reset per source (matters on the many-sources test: 291 sources).
- Fast input via `sys.stdin.buffer.read().split()` + `map(int, ...)`, exact Python integers throughout.

## Verified

- All 4 kit examples byte-identical to the reference outputs (`ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`).
- 300 random graphs vs Floyd–Warshall brute force (self-loops, parallel edges, weight 0, weights up to 10^12, unreachable, N=1, Q=0): 0 mismatches.
- Local timings (this VM, Python 3.12, wall incl. interpreter start): p1-practice 0.25–0.39 s; 20k-node chain 0.17 s; fan-out 0.37 s; 150 disconnected components / 291 sources 0.34 s; worst synthetic (25k nodes, 60k edges, 50k queries, reach above the hidden-test cap) 0.64 s — all well inside the 1.65 s caps.

---

<sub>Entered on [make.fun](https://make.fun/?ref=toto-iswanto&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
