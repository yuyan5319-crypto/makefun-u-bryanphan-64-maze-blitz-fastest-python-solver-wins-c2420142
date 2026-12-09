# 64-Maze Blitz: Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/yuyan5319-crypto/makefun-u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/yuyan5319-crypto/makefun-u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Bidirectional breadth-first search maze solver in pure Python 3 (standard
library only).

For each maze in a batch it finds the fewest 4-directional steps from `S`
to `E`, or `-1` if `E` cannot be reached.

## How it works

- The maze is laid out as one flat grid padded with walls, so neighbour
  lookups are plain index arithmetic (`p - 1`, `p + 1`, `p - w`, `p + w`)
  with no bounds checks.
- Search runs from both ends at once, level by level, always expanding
  the smaller frontier, and stops the moment the two searches meet.
- Walls are pre-marked in the visited array with a single C-level
  `bytes.translate`, so the inner loop is just bytearray lookups.

## Usage

Grading mode (reads the batch, writes the answers):

```
python3 main.py        # reads /input/<id>.in, writes /output/<id>.out
```

Sample mode (pipes stdin/stdout, as in the listing's sample check):

```
python3 main.py < sample.txt
```
