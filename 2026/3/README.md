# 2026 Day 3: Foggy Forest

## Problem Summary

Given a 2D grid of trees (`#`) and empty ground (`.`), count how many groups of four trees form the exact four corners of a square:

- **Part 1**: Only grid-aligned squares.
- **Part 2**: Squares at any rotation (arbitrary integer-coordinate edge vectors).

## Solution

### Part 1 ([part1.py](part1.py))

For each row `r`, collect the sorted column indices of `#` cells. For every pair of trees `(r, c1)` and `(r, c2)` with `c1 < c2`, let `d = c2 - c1`. Check if `r + d` is within the grid and both `(r + d, c1)` and `(r + d, c2)` contain `#`. Every grid-aligned square has a unique top edge `(r, c1) -> (r, c2)`, so each square is counted once.

- **Answer**: `357`

### Part 2 ([part2.py](part2.py))

Every square on the integer lattice has a unique lexicographically smallest vertex $P_0 = (r_0, c_0)$ (smallest row, breaking ties by smallest column). From $P_0$, exactly one adjacent vertex $P_1 = (r_0 + dr, c_0 + dc)$ has $dr \ge 0$ and $dc > 0$. The remaining two vertices are uniquely fixed by rotating the edge vector $(dr, dc)$ by $90^\circ$ clockwise in `(row, col)` coordinates:

$$P_2 = (r_0 + dc, c_0 - dr), \quad P_3 = (r_0 + dr + dc, c_0 + dc - dr)$$

Iterating over ordered pairs of trees $(P_0, P_1)$ with $r_1 \ge r_0$ and $c_1 > c_0$, and checking whether $P_2$ and $P_3$ are in-bounds `#` cells, counts every square of any orientation exactly once in $O(T^2)$ time ($T = 1463$ trees on the $141 \times 141$ input grid).

- **Answer**: `1588`
