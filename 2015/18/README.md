# Advent of Code 2015 — Day 18: Like a GIF For Your Yard

## Problem Summary

We simulate Conway's Game of Life on a 100×100 grid of lights (`#` = on, `.` = off) for 100 simultaneous steps, where out-of-bounds neighbors count as off:

- An **on** light stays on if 2 or 3 of its 8 neighbors are on; otherwise it turns off.
- An **off** light turns on if exactly 3 of its 8 neighbors are on; otherwise it stays off.

## Solution

### Part 1 ([`part1.py`](part1.py))

Represent the grid as a 2D NumPy `uint8` array of `0`s and `1`s. At each step, zero-pad the grid by 1 cell on all sides and sum the 8 shifted slices to compute every cell's active neighbor count in vectorized form. Apply the Game of Life transition rules for 100 steps and sum the grid.

- **Answer**: `821`

### Part 2 ([`part2.py`](part2.py))

The four corner lights (`(0, 0)`, `(0, -1)`, `(-1, 0)`, `(-1, -1)`) are stuck in the **on** state. Force all four corners to `1` in the initial configuration and after every transition step for 100 steps, then sum the grid.

- **Answer**: `886`
