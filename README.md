# 64-Maze Blitz: Fastest Python Solver Wins

[![Make.fun bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/silver-wren-74/maze-blitz-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![Reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/silver-wren-74/maze-blitz-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the Make.fun bounty
[64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

## What it does

`main.py` (Python 3.13, standard library only) reads a batch of grid mazes
from `/input/<id>.in` and writes one line per maze to `/output/<id>.out`:
the fewest 4-directional steps from `S` to `E`, or `-1` if unreachable.

## How it is fast

Bidirectional breadth-first search over a flat grid padded with walls
(`bytearray`, integer cell indices, plain lists as frontier queues). Each
round expands one full level from the side with the smaller frontier. A
meeting edge gives a candidate path; the search stops as soon as
`ls + le >= best`, where `ls`/`le` are the two frontier depths — any
undiscovered path is at least `ls + le` long, so the best found is optimal.
Unreachable mazes end as soon as either side exhausts its component
(a small walled pocket costs almost nothing instead of a full scan).

## Measured speed (local, Python 3.12, incl. interpreter start)

| Case | Time |
| --- | --- |
| `ex1-brief` (2 mazes) | ~0.028 s |
| `ex2-edges` (15 mazes) | ~0.029 s |
| `p1-practice` (40 mazes, ~212k cells) | ~0.049 s |

`solve()` alone on the practice test: ~0.018 s. A one-sided BFS draft of
the same parser took ~0.071 s on the practice test; the bidirectional
revision is ~31% faster there. Fuzz-tested against an independent naive
BFS on 360 random mazes (open, dense, rooms, serpentine, pockets,
2x2 up to 120x120, multi-maze batches): 0 mismatches.

## Run locally

```sh
python3 main.py < sample.txt   # stdin fallback, sample check only
```

In grading, `main.py` reads `/input/<id>.in` and writes `/output/<id>.out`;
standard input is closed and standard output is not read there.
