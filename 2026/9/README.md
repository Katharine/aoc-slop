# 2026 Day 9: Peaceful Parlor

## Problem Summary

We are given a grid representing a PCB mainboard with obstructions (`#`), intact traces (`|`, `-`, `F`, `7`, `L`, `J`), and damaged traces (`.`). Every non-obstruction tile must be a trace connecting in exactly two orthogonal directions (never off-board or into `#`), and connections between adjacent tiles must agree.

Each known trace tile at 0-indexed `(row, col)` has print time `base_cost * (1 + row + 1000 * col)`, where base costs are `|: 2`, `-: 3`, `F: 5`, `7: 7`, `L: 11`, `J: 13`.

## Part 1 (`part1.py`)

We iteratively apply local degree-2 constraint propagation:

- For each unresolved `.` cell, inspect its four orthogonal neighbors.
- Board boundaries, `#` tiles, and known traces that do not point toward this cell forbid that direction; known traces that point toward this cell require that direction.
- Filter the six valid trace shapes to those satisfying all required and forbidden directions. Whenever only one candidate shape remains, assign it and repeat until a fixed point is reached.

Sum the weighted print time over all known (initially intact plus deduced) trace tiles.

- **Answer:** `7875755811`

## Part 2 (`part2.py`)

All non-obstruction traces must form a **single connected closed loop**.

We model each shared orthogonal border between adjacent non-`#` tiles as a tri-state edge (`True`, `False`, or `None`) and repeatedly propagate two rules until convergence:

1. **Degree-2 propagation:** If a cell already has 2 `True` incident edges, all remaining unknown incident edges must be `False`; if `len(true) + len(unknown) == 2`, all remaining unknown incident edges must be `True`.
2. **Premature-loop elimination:** Trace maximal open chains of `True` edges. If a chain has fewer tiles than the total number of non-`#` tiles and its two endpoints share an unknown edge, that edge would close a smaller disjoint loop and is therefore set to `False`.

On the puzzle input (and all examples), these two rules resolve every single edge uniquely into one Hamiltonian cycle over all 19,030 non-`#` cells. We verify every cell has degree 2, matches all input clues, and belongs to a single connected component, then compute the total print time.

- **Answer:** `8676047771`
