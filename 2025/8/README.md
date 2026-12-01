# Advent of Code 2025 - Day 8: Playground

## Problem Summary

We are given the 3D coordinates `(X, Y, Z)` of 1,000 electrical junction boxes suspended in space. Pairs of junction boxes are considered in increasing order of straight-line (Euclidean) distance and connected into electrical circuits.

## Solution Approach

Because Euclidean distance is strictly monotonic with squared Euclidean distance:

$$(x_1 - x_2)^2 + (y_1 - y_2)^2 + (z_1 - z_2)^2$$

we compute all $\binom{n}{2}$ pairwise squared distances using exact integer arithmetic, sort all pairs in ascending order, and track connected components (circuits) using a Disjoint Set Union (Union-Find) data structure with path halving and union by size.

### Part 1 ([`part1.py`](part1.py))

Process the **1,000 closest pairs** of junction boxes in sorted order (pairs whose endpoints are already in the same circuit still count among the 1,000 closest pairs, per the problem statement). Afterward, collect the sizes of all remaining disjoint circuits and multiply the three largest sizes.

- **Answer**: `79056`

### Part 2 ([`part2.py`](part2.py))

Continue processing pairs in ascending distance order (Kruskal's minimum spanning tree algorithm) until all junction boxes merge into a single circuit (when the number of disjoint components drops from `n` to `1`). Multiply the `X` coordinates of the two junction boxes in that final connecting edge.

- **Answer**: `4639477`
