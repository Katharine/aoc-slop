# 2023 Day 13: Point of Incidence

## Overview

Each puzzle input block is a 2D grid of ash (`.`) and rocks (`#`) containing a line of reflection either horizontally between two rows or vertically between two columns. Summarizing a pattern adds the number of columns to the left of a vertical reflection line, or `100` times the number of rows above a horizontal reflection line.

## Part 1 (`part1.py`)

For a grid of `n` rows, a horizontal reflection line after row `r` (`1 <= r < n`) is valid if every reflected pair of rows within bounds matches identically: `grid[r - 1 - i] == grid[r + i]` for `0 <= i < min(r, n - r)`.

Vertical reflection lines are found with the exact same routine applied to the transposed grid (columns as strings). Summing `100 * h + v` across all patterns gives the answer **`29130`**.

## Part 2 (`part2.py`)

Each mirror has exactly one smudge—a single `.`/`#` cell that must be flipped to produce a *different* valid reflection line.

Because every reflected pair of cells across a candidate line `r` consists of two distinct cells, flipping one cell changes the equality status of at most one reflected pair. Therefore, a candidate reflection line becomes valid after fixing one smudge (and was not already the Part 1 reflection line) if and only if the total number of mismatched characters across all reflected pairs is **exactly 1**.

Counting mismatches for every horizontal and vertical candidate line and selecting the unique line with mismatch count `1` gives the answer **`33438`**.
