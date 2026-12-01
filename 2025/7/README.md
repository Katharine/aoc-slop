# Advent of Code 2025 — Day 7: Laboratories

## Problem Overview

A tachyon beam starts at `S` in a 2D manifold diagram and moves straight downward row by row. Empty space (`.`) lets the beam pass straight through, while a splitter (`^`) stops the incoming beam and emits two new beams immediately to its left (`c - 1`) and right (`c + 1`), continuing downward.

## Part 1 (`part1.py`)

In the classical manifold, beams emitted into the same column merge into a single beam. We simulate row by row using a `set` of active column indices:

- Start with `{start_col}` at the row of `S`.
- For each subsequent row and each active column `c`:
  - If `grid[r][c] == "^"`, increment the split counter by `1` and add `c - 1` and `c + 1` (within grid bounds) to the next row's active set.
  - Otherwise, keep `c` in the next row's active set.

This runs in $O(R \cdot C)$ time and counts every splitter hit by at least one beam.

- **Answer:** `1537`

## Part 2 (`part2.py`)

In the quantum manifold, a single particle takes both the left and right branches at every splitter, splitting time into separate timelines that do not merge even when paths reconverge at the same column.

Instead of a set of active columns, we use row-by-row dynamic programming (`dict[int, int]`) mapping each column `c` to the number of distinct timelines currently at `c`:

- Initialize `timelines[start_col] = 1`.
- For each subsequent row and each `(c, count)` in `timelines`:
  - If `grid[r][c] == "^"`, add `count` to `next_timelines[c - 1]` and `next_timelines[c + 1]` (or to `exited` if out of bounds).
  - Otherwise, add `count` to `next_timelines[c]`.

After the final row, the total number of timelines is the sum of all counts in `timelines` (plus any `exited`). This also runs in $O(R \cdot C)$ time.

- **Answer:** `18818811755665`
