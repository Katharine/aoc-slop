# Advent of Code 2024 — Day 12: Garden Groups

## Problem Summary

Given a 2D grid of garden plots where each cell contains a single plant type (a letter), orthogonally connected plots of the same plant type form a **region**.

- **Part 1**: Compute the total fencing price across all regions, where each region's price is `area * perimeter`.
- **Part 2**: Under a bulk discount, each straight section of fence counts as a single **side** (preserving orientation—inside vs. outside—so sections meeting diagonally do not merge). Compute the total price across all regions as `area * sides`.

## Approach

### Part 1 ([part1.py](part1.py))
- Scan the grid and run BFS from each unvisited cell to find its 4-connected region.
- Each visited cell increments `area` by 1.
- For each of its 4 orthogonal neighbors, if the neighbor is out of bounds or has a different plant type, increment `perimeter` by 1.
- Accumulate `area * perimeter` for every region.

### Part 2 ([part2.py](part2.py))
- Use the same BFS to find each region's `area` and collect every directed unit boundary segment `(r, c, dr, dc)` where `(r, c)` is in the region and `(r + dr, c + dc)` is outside the region.
- Storing the outward normal `(dr, dc)` distinguishes inside vs. outside boundaries, naturally handling holes and diagonally adjacent regions without merging across diagonal corners.
- Count distinct straight sides by counting only the starting segment of each maximal contiguous run:
  - Horizontal segments (`dr != 0`): count `(r, c, dr, dc)` iff `(r, c - 1, dr, dc)` is not in the fence set.
  - Vertical segments (`dc != 0`): count `(r, c, dr, dc)` iff `(r - 1, c, dr, dc)` is not in the fence set.
- Accumulate `area * sides` for every region.

Both parts run in $O(R \cdot C)$ time and space.

## Answers

- **Part 1**: `1449902`
- **Part 2**: `908042`
