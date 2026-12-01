# Advent of Code 2022 - Day 12: Hill Climbing Algorithm

## Problem Summary

Given a 2D elevation grid where `a`–`z` represent elevations `0`–`25`, `S` is the starting position (elevation `a`), and `E` is the destination (elevation `z`), you may step orthogonally to an adjacent cell if its elevation is at most `1` higher than your current cell (it may be arbitrarily lower).

- **Part 1**: Find the fewest steps from `S` to `E`.
- **Part 2**: Find the fewest steps from any square with elevation `a` (including `S`) to `E`.

## Approach

Both parts reduce to unweighted shortest-path search on a directed grid graph and are solved in $O(R \cdot C)$ time and space using Breadth-First Search (BFS):

- **Part 1 (`part1.py`)**: Run a standard BFS starting from `S`, allowing transitions from `(r, c)` to adjacent `(nr, nc)` whenever `elev[nr][nc] <= elev[r][c] + 1`, stopping as soon as `E` is reached.
- **Part 2 (`part2.py`)**: Run a multi-source BFS seeded with all squares at elevation `0` (`a` and `S`) at distance `0`, with the same transition rule, returning the first distance at which `E` is reached.

## Answers

- **Part 1**: `447`
- **Part 2**: `446`
