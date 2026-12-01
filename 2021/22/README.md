# Advent of Code 2021 - Day 22: Reactor Reboot

## Problem Summary

We are given a sequence of reboot steps, each specifying an axis-aligned 3D cuboid (`x=x1..x2,y=y1..y2,z=z1..z2`) and whether to turn all integer-coordinate cubes inside it `on` or `off`. All cubes start `off`.

- **Part 1**: Count how many cubes are `on` within the initialization region `[-50, 50]^3`.
- **Part 2**: Count how many cubes are `on` across the entire unbounded 3D grid.

## Approach

Both parts are solved using **signed cuboid inclusion-exclusion** (maintaining a `Counter` mapping each axis-aligned cuboid to an integer weight):

1. Maintain the invariant that for every lattice point $p \in \mathbb{Z}^3$, the sum of weights of all stored cuboids containing $p$ is $1$ if $p$ is currently `on`, and $0$ if $p$ is `off`.
2. For each step `(on/off, C)`:
   - For every existing cuboid `(B, w)` in the map, compute the intersection $I = B \cap C$. If non-empty, accumulate `-w` into the pending updates for $I$. This cancels out the existing contribution of every point inside $C$, resetting all points in $C$ to net weight `0`.
   - If the step is `on`, add `+1` to the pending updates for $C$, setting all points in $C$ to net weight `1`.
   - Merge pending updates into the map, removing entries whose weight becomes `0`.
3. After all steps, the total number of `on` cubes is $\sum_{(B, w)} w \cdot \operatorname{volume}(B)$.

For **Part 1**, each step's cuboid is intersected with `[-50, 50]^3` before processing (skipping cuboids outside the region), since steps affect each cube independently. For **Part 2**, the same algorithm runs without clamping and completes in ~64 ms on the 420-step input.

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2021/22/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2021/22/part2.py
```

## Results

- **Part 1**: `591365`
- **Part 2**: `1211172281877240`
