# 64-Maze Blitz: Fastest Python Solver

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/maelaozera/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

A fast, exact shortest-path solver for batches of grid mazes, written in
pure Python 3.13 (standard library only, single file `main.py`).

The program reads a batch of mazes from `/input/<id>.in` and writes one
answer per maze to `/output/<id>.out`: the minimum number of 4-directional
steps from `S` to `E`, or `-1` if `E` cannot be reached.

Method: bidirectional breadth-first search, level by level, over a flat
one-dimensional grid padded with walls, so no bounds checks are needed.
Walls are pre-marked in the visited array, so the inner loop tests a
single byte per neighbour. The two searches expand one level at a time,
alternating sides; the first level in which they meet yields the
shortest distance.

Entry for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).
