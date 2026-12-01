# Advent of Code 2023 - Day 17: Clumsy Crucible

## Problem Summary

We are given a grid of single-digit heat-loss values and need to find the minimum-heat-loss path from the top-left corner `(0, 0)` to the bottom-right corner `(R - 1, C - 1)`, incurring a cell's heat loss upon entering it (not the starting cell), without reversing direction:

- **Part 1**: The crucible can move at most **3** consecutive blocks in the same direction before turning 90 degrees left or right.
- **Part 2**: The ultra crucible must move at least **4** consecutive blocks in a direction before turning (or stopping at the destination) and at most **10** consecutive blocks without turning.

## Approach

Both parts reduce to Dijkstra's shortest-path algorithm over a compact state space:

- **State**: `(row, col, axis)` where `axis` is `0` if the next move must be horizontal (left/right) or `1` if the next move must be vertical (up/down). We seed the priority queue with both `(0, 0, 0)` and `(0, 0, 1)` at cost `0`.
- **Transitions**: From `(r, c, axis)`, step in both directions along `axis` for `1 .. max_steps` cells, accumulating heat loss along the way. Whenever `step >= min_steps`, relax `(nr, nc, 1 - axis)`.
- **Why this works**:
  - Alternating between horizontal and vertical axes automatically prevents reversing direction and enforces that every straight segment is maximal between 90-degree turns.
  - Requiring `step >= min_steps` before recording a transition ensures the crucible moves at least `min_steps` blocks both before turning and before stopping at the target.
  - Because `axis` has only 2 values, the state space is just $2 \cdot R \cdot C$ nodes, running in milliseconds on the $141 \times 141$ input grid.

## Answers

- **Part 1** (`min_steps=1, max_steps=3`): `886` (`part1.py`)
- **Part 2** (`min_steps=4, max_steps=10`): `1055` (`part2.py`)
