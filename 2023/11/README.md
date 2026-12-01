# 2023 Day 11: Cosmic Expansion

## Problem Summary

Given a 2D grid of empty space (`.`) and galaxies (`#`), any row or column containing no galaxies expands by a given factor. The shortest path between any two galaxies moves only orthogonally (up, down, left, right), so the distance between two galaxies is their Manhattan distance in the expanded grid. We want the sum of shortest path lengths across all unordered pairs of galaxies.

- **Part 1**: Each empty row/column becomes `2` times as large (`expansion = 2`).
- **Part 2**: Each empty row/column becomes `1,000,000` times as large (`expansion = 1_000_000`).

## Approach

Instead of physically expanding the grid (which would be infeasible for Part 2), we map each galaxy's original `(r, c)` coordinate directly to its expanded coordinate using prefix sums of empty rows and columns:

- For every empty row before `r`, add `expansion - 1` to `r`.
- For every empty column before `c`, add `expansion - 1` to `c`.

Since Manhattan distance $|r_i - r_j| + |c_i - c_j|$ separates cleanly into independent 1D row and column sums, we sort each coordinate list of length $N$ and compute the exact sum of all pairwise differences in $O(N \log N)$ time:

$$\sum_{0 \le i < j < N} (x_j - x_i) = \sum_{k=0}^{N-1} x_k (2k - N + 1)$$

## Solutions

- [part1.py](part1.py) — Part 1 (`expansion = 2`): `9627977`
- [part2.py](part2.py) — Part 2 (`expansion = 1_000_000`): `644248339497`
