# Advent of Code 2024 — Day 6: Guard Gallivant

## Part 1

Simulate the guard's patrol protocol on the 2D grid starting from `^` (facing up):

- If the cell directly ahead is an obstruction (`#`), turn right 90 degrees (`up -> right -> down -> left`).
- Otherwise, step forward one cell.
- Stop once the next step leaves the grid bounds.

Tracking all visited `(row, col)` coordinates in a set (including the starting position) yields the number of distinct positions visited (**4819**).

- Solution: [`part1.py`](part1.py)

## Part 2

We want to count how many positions (excluding the guard's starting position) can hold a single new obstruction that traps the guard in a loop.

Key optimizations:

1. **Candidate pruning**: Only positions visited along the guard's original Part 1 path (minus the starting cell) can ever alter the guard's trajectory.
2. **Jump-table simulation**: Instead of stepping one cell at a time for every candidate obstruction, we precompute four jump tables (`stop_up`, `stop_right`, `stop_down`, `stop_left`) giving the stopping coordinate right before the next existing `#` in each direction (or `-1` if the guard exits the grid).
3. **Loop detection**: For each candidate obstruction `(ob_r, ob_c)`, we simulate segment-to-segment jumps, checking whether `(ob_r, ob_c)` intercepts the current segment before the precomputed stop. Recording `(row, col, direction)` at each turn detects loops as soon as any directed turn state repeats.

This tests all candidates in milliseconds and finds **1796** valid obstruction positions.

- Solution: [`part2.py`](part2.py)
