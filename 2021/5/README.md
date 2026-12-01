# 2021 Day 5: Hydrothermal Venture

## Problem Summary

Given a list of hydrothermal vent line segments (`x1,y1 -> x2,y2`) on an integer grid, count how many grid points are covered by at least two overlapping lines.

## Solutions

### Part 1 (`part1.py`)
- Parse each segment's endpoints `(x1, y1)` and `(x2, y2)` and filter to only horizontal (`y1 == y2`) or vertical (`x1 == x2`) segments.
- Compute unit step increments `dx = sign(x2 - x1)` and `dy = sign(y2 - y1)`, step across all `max(|x2 - x1|, |y2 - y1|) + 1` inclusive points, and tally point coverage in a `collections.Counter`.
- Count the number of points with coverage `>= 2`.
- **Answer:** `7142`

### Part 2 (`part2.py`)
- Remove the horizontal/vertical filter so that 45-degree diagonal segments are also included.
- The same unit-step rasterization (`dx`, `dy` in `{-1, 0, 1}`) visits every integer grid point along horizontal, vertical, and 45-degree diagonal segments.
- Count the number of points with coverage `>= 2`.
- **Answer:** `20012`
