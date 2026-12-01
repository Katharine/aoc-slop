# Advent of Code 2023 - Day 16: The Floor Will Be Lava

## Problem Overview

A beam of light travels through a 2D grid of empty spaces (`.`), mirrors (`/` and `\`), and splitters (`|` and `-`). Beams pass straight through empty spaces and pointy ends of splitters, reflect 90 degrees off mirrors, and split into two perpendicular beams when hitting the flat side of a splitter. Any tile visited by at least one beam becomes energized.

## Solutions

### Part 1 (`part1.py`)

Simulate the beam starting at `(0, 0)` moving right `(0, 1)` using an iterative depth-first search over directed states `(row, col, dr, dc)`:

- Maintain a `seen` set of `(row, col, dr, dc)` states to terminate cycles and avoid redundant work.
- Maintain an `energized` set of unique `(row, col)` coordinates reached.
- Update directions per tile:
  - `.` or splitter hit on its pointy end: keep `(dr, dc)`
  - `/`: reflect to `(-dc, -dr)`
  - `\`: reflect to `(dc, dr)`
  - `|` hit horizontally: push `(-1, 0)` and `(1, 0)`
  - `-` hit vertically: push `(0, -1)` and `(0, 1)`

The answer is `len(energized)` (`6361`).

### Part 2 (`part2.py`)

Run `count_energized` from `part1.py` across all possible edge entry configurations:

- Top row heading down: `(0, c, 1, 0)`
- Bottom row heading up: `(rows - 1, c, -1, 0)`
- Leftmost column heading right: `(r, 0, 0, 1)`
- Rightmost column heading left: `(r, cols - 1, 0, -1)`

Taking the maximum over all `2 * (rows + cols)` starting states yields `6701`.
