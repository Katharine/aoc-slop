# 2025 Day 6: Trash Compactor

## Overview

The puzzle input is a wide ASCII math worksheet arranged horizontally as a grid of columns. Individual problems are separated by full columns of spaces, and the bottom row of each problem block contains its operator (`+` or `*`). Both parts ask for the grand total obtained by summing all individual problem results.

## Part 1 (`part1.py`)

In Part 1, each problem's operands are written horizontally on the rows above the operator, ignoring horizontal alignment within the problem block.

1. Pad all lines to the maximum line width and identify separator columns where every row contains a space.
2. Partition the grid into contiguous non-separator column ranges `[start, end)`.
3. For each block, read the operator from the last row and parse each upper row slice as an integer.
4. Apply `sum` (`+`) or `math.prod` (`*`) and accumulate into the grand total.

**Answer:** `5227286044585`

## Part 2 (`part2.py`)

In Part 2, cephalopod math is read column-by-column right-to-left: each column within a problem block represents a single integer with its most significant digit at the top and least significant digit at the bottom.

1. Reuse the same full-space column partitioning to isolate each problem block `[start, end)`.
2. For each column `col` from `end - 1` down to `start`, concatenate the characters from all rows above the operator row, strip surrounding spaces, and parse the resulting digit string as an integer.
3. Combine the block's numbers using its bottom-row operator (`+` or `*`) and sum all problem results.

**Answer:** `10227753257799`
