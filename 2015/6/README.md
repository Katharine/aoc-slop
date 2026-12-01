# Advent of Code 2015 - Day 6: Probably a Fire Hazard

## Overview

We simulate a sequence of rectangular grid instructions (`turn on`, `turn off`, `toggle`) over a `1000 x 1000` grid of lights, where each coordinate pair `x1,y1 through x2,y2` specifies opposite inclusive corners of a rectangle.

## Part 1 (`part1.py`)

Each light is boolean (initially `False`). Using a `1000 x 1000` NumPy boolean array (`dtype=bool`), each instruction updates the inclusive slice `grid[x1:x2+1, y1:y2+1]` in vectorized form:

- `turn on`: assign `True`
- `turn off`: assign `False`
- `toggle`: XOR with `True` (`^= True`)

After applying all instructions in order, `int(grid.sum())` gives the total number of lit lights.

- **Answer:** `377891`

## Part 2 (`part2.py`)

Each light instead tracks a non-negative integer brightness (initially `0`). Using a `1000 x 1000` NumPy signed integer array (`dtype=np.int64`), each instruction updates the inclusive slice `region = grid[x1:x2+1, y1:y2+1]`:

- `turn on`: `region += 1`
- `turn off`: `region -= 1` followed by in-place clamping `np.maximum(region, 0, out=region)`
- `toggle`: `region += 2`

After all instructions, `int(grid.sum())` gives the total brightness across all lights.

- **Answer:** `14110788`
