# Advent of Code 2020 - Day 17: Conway Cubes

## Overview

Day 17 is a higher-dimensional variant of Conway's Game of Life played on an infinite grid for 6 cycles:

- An **active** cube stays active if it has **2 or 3** active neighbors; otherwise it becomes inactive.
- An **inactive** cube becomes active if it has **exact 3** active neighbors; otherwise it stays inactive.

## Approach

Rather than maintaining a dense bounding box, both parts store only the set of currently active coordinates:

1. **Neighbor counting (`collections.Counter`)**: For each active coordinate, iterate over all non-zero offset tuples in `{-1, 0, 1}^d` (26 neighbors in 3D, 80 in 4D) and increment the neighbor count for every adjacent coordinate.
2. **State transition**: The next set of active cubes consists of every coordinate with count `3`, plus every coordinate with count `2` that was already in the active set.

### Part 1 (`part1.py`)
- Operates on 3D coordinates `(x, y, z)` initialized from the 2D input slice at `z = 0`.
- Simulates 6 cycles and returns the number of active cubes: **319**.

### Part 2 (`part2.py`)
- Extends the exact same sparse neighbor-counting simulation to 4D hypercubes `(x, y, z, w)` initialized at `z = 0, w = 0`.
- Simulates 6 cycles and returns the number of active hypercubes: **2324**.
