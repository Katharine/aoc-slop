# Advent of Code 2023 - Day 18: Lavaduct Lagoon

## Problem Summary

We are given a dig plan consisting of orthogonal steps (`U`, `D`, `L`, `R`) with distances and 6-digit hexadecimal color codes. Following the instructions carves out a closed 1-meter-wide trench loop on an integer grid, and the interior is then excavated as well. The goal is to find the total number of 1-cubic-meter grid cells (boundary + interior) inside the lagoon.

- **Part 1**: Use the direction letter and integer distance directly from each line.
- **Part 2**: Decode each 6-digit hexadecimal color code as the true instruction: the first 5 hex digits give the distance, and the last digit encodes the direction (`0=R`, `1=D`, `2=L`, `3=U`).

## Solution Approach

Because the trench traces a simple closed polygon whose vertices lie on integer lattice points, we can compute the exact cell count in $O(N)$ time and $O(1)$ space without building a grid (which is essential for Part 2's ~10^6-scale step lengths):

1. **Shoelace Formula**: Track the current vertex $(x, y)$ as each step $(dx \cdot n, dy \cdot n)$ is processed and accumulate twice the signed polygon area:
   $$2A = \left|\sum_{i=0}^{N-1} (x_i y_{i+1} - x_{i+1} y_i)\right|$$
2. **Pick's Theorem**: For a simple lattice polygon with area $A$, interior lattice points $I$, and boundary lattice points $B$ (the perimeter $\sum n_i$):
   $$A = I + \frac{B}{2} - 1 \implies I + B = A + \frac{B}{2} + 1 = \frac{2A + B}{2} + 1$$

This single formula handles both Part 1 (`part1.py`) and Part 2 (`part2.py`) cleanly using Python's arbitrary-precision integers.

## Answers

- **Part 1**: `50465`
- **Part 2**: `82712746433310`
