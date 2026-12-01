# Advent of Code 2018 — Day 3: No Matter How You Slice It

## Overview

Each input line defines a rectangular fabric claim of the form `#<id> @ <x>,<y>: <w>x<h>`, specifying a rectangle of width `w` and height `h` starting `x` inches from the left edge and `y` inches from the top edge.

Both parts parse all claims with a regular expression and rasterize them onto a 2D `numpy` integer array sized dynamically to `(max(y + h), max(x + w))`. For every claim, we increment the slice `grid[y : y + h, x : x + w] += 1`.

## Part 1 (`part1.py`)

Count the number of square inches covered by two or more claims:

```python
int(np.count_nonzero(grid >= 2))
```

- **Answer:** `113576`

## Part 2 (`part2.py`)

Find the unique claim that does not overlap with any other claim. A claim is completely intact if and only if every cell in its rectangle has a count of exactly `1` in the accumulated grid:

```python
np.all(grid[y : y + h, x : x + w] == 1)
```

- **Answer:** `825`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2018/3/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2018/3/part2.py
```
