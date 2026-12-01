# Advent of Code 2024 — Day 8: Resonant Collinearity

## Problem Summary

Given a 2D grid of antennas where each non-`.` character represents an antenna tuned to a specific frequency (`a-z`, `A-Z`, `0-9`), determine how many unique grid positions within the map bounds contain an antinode.

## Part 1 (`part1.py`)

For every pair of antennas `(r1, c1)` and `(r2, c2)` sharing the same frequency, let `(dr, dc) = (r2 - r1, c2 - c1)`. An antinode appears on each side where one antenna is twice as far away as the other:

- `(r1 - dr, c1 - dc)`
- `(r2 + dr, c2 + dc)`

We group antenna coordinates by frequency, iterate over all unordered pairs within each frequency, collect all resulting antinodes that lie inside the grid bounds into a set, and return its size.

**Answer:** `396`

## Part 2 (`part2.py`)

With resonant harmonics, an antinode occurs at *any* integer grid position collinear with at least two antennas of the same frequency (including the antenna positions themselves whenever a frequency has at least two antennas).

For each pair `(r1, c1)` and `(r2, c2)` of the same frequency, we normalize the step vector `(dr, dc)` by `gcd(dr, dc)` to get the primitive grid step `(sr, sc)`. Stepping both forward and backward from `(r1, c1)` until leaving the grid bounds visits every collinear grid point on the line. Collecting all unique in-bounds coordinates into a set gives the answer.

**Answer:** `1200`
