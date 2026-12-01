# Advent of Code 2017 - Day 19: A Series of Tubes

## Problem Summary

A network packet enters a 2D ASCII routing diagram from the only `|` on the top row, moving downward. It follows lines (`|`, `-`, and letters) straight through crossings, turns 90 degrees at `+` corners toward the adjacent non-space path, and stops upon stepping off the path into a space.

- **Part 1**: Collect all letters encountered along the path in order (`YOHREPXWN`).
- **Part 2**: Count the total number of steps taken from entering the diagram through the final cell of the path (`16734`).

## Approach

Pad all rows to uniform width, locate the starting column via `grid[0].index("|")` with initial direction `(dr, dc) = (1, 0)`, and simulate one cell per iteration while the current cell is in bounds and not a space:

1. **Part 1** ([part1.py](part1.py)): Append any alphabetic character (`ch.isalpha()`) to the result list. At each `+`, inspect the two perpendicular directions `(-dc, dr)` and `(dc, -dr)` and switch to the unique non-space neighbor.
2. **Part 2** ([part2.py](part2.py)): Reuse the identical traversal and increment a step counter once for each valid non-space cell visited (which includes stepping onto the initial `|` and the final cell).

Both parts run in $O(L)$ time where $L$ is the path length (at most proportional to the grid size).
