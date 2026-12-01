# Advent of Code 2017 — Day 21: Fractal Art

## Overview

Starting from a `3x3` pixel grid (`.#./..#/###`), each iteration subdivides the grid into `2x2` squares (if the grid size is divisible by 2) or `3x3` squares (otherwise, divisible by 3), and replaces each square with a `3x3` or `4x4` square according to a book of enhancement rules. Input patterns may be matched under any rotation or reflection (the 8 symmetries of $D_4$), while output patterns are never rotated or flipped.

## Part 1 (`part1.py`)

- Precompute all 8 dihedral symmetries (4 rotations $\times$ horizontal flip) for each input pattern in the rulebook and store them in a lookup dictionary mapping pattern tuples to their output grids.
- Directly simulate 5 enhancement steps on the full grid (growing in size $3 \to 4 \to 6 \to 9 \to 12 \to 18$) and count the `#` pixels.
- **Answer:** `205`

## Part 2 (`part2.py`)

- Counting active pixels after 18 iterations yields a grid of size $3 \times 3^6 = 2187$ ($4{,}782{,}969$ pixels).
- Rather than materializing the full grid, observe that starting from a `3x3` block, every 3 iterations follow the sizes $3 \to 4 \to 6 \to 9$:
  - At $t = 3m$, the grid size is $3^{m+1}$ (always odd), so it splits along `3x3` boundaries.
  - At $t = 3m + 1$ and $t = 3m + 2$, each `3x3` block has expanded to `4x4` and `6x6` respectively—both divisible by 2—so `2x2` subdivisions never cross block boundaries.
  - At $t = 3m + 3$, each original `3x3` block has become a `9x9` grid, which decomposes cleanly into 9 independent `3x3` blocks.
- We maintain a `Counter` of `3x3` block frequencies and advance 3 iterations at a time (`expand_3_steps`, memoized per distinct `3x3` block), applying any remaining `iterations % 3` steps individually before summing `#` pixels.
- **Answer:** `3389823`
