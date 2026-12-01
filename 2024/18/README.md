# 2024 Day 18: RAM Run

## Problem Summary

A 2D memory grid with coordinates `0..70` along both axes starts at `(0, 0)` with an exit at `(70, 70)`. Bytes fall onto the grid in the order listed in the puzzle input, corrupting those coordinates so they cannot be entered. Movement is 4-directional (up, down, left, right) within grid bounds.

## Solutions

### Part 1 (`part1.py`)

- Place the first `1024` falling byte coordinates into a `corrupted` set.
- Run a Breadth-First Search (BFS) from `(0, 0)` to `(70, 70)` avoiding corrupted cells to find the shortest path length.
- **Answer:** `246`

### Part 2 (`part2.py`)

- Reachability from `(0, 0)` to `(70, 70)` is monotonic as more bytes fall: once the exit becomes unreachable, it stays unreachable.
- Binary search over the prefix length `k` (from `1` to `len(coords)`) using BFS reachability checks to find the smallest `k` where `(70, 70)` is no longer reachable from `(0, 0)`.
- Return the `k`-th byte (`coords[k - 1]`) formatted as `X,Y`.
- **Answer:** `22,50`
