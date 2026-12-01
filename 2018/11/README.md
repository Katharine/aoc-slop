# Advent of Code 2018 — Day 11: Chronal Charge

## Problem Summary

Given a grid serial number, each cell `(x, y)` in a `300 × 300` grid (`1 <= x, y <= 300`) has a power level computed from its rack ID `r = x + 10`:

```
power(x, y) = (((r * y + serial) * r) // 100) % 10 - 5
```

- **Part 1**: Find the top-left coordinate `X,Y` of the `3 × 3` square with the largest total power.
- **Part 2**: Find the `X,Y,size` identifier of the `size × size` square (`1 <= size <= 300`) with the largest total power.

## Approach

Both parts use a **2D summed-area table (prefix sum table)** `sat`, where `sat[y][x]` stores the sum of power levels in the rectangle `[1..x] × [1..y]`:

- Building `sat` takes $O(N^2)$ time ($N = 300$).
- Querying the total power of any `k × k` square with top-left `(x, y)` takes $O(1)$ time via inclusion-exclusion:
  ```
  sat[y + k - 1][x + k - 1] - sat[y - 1][x + k - 1] - sat[y + k - 1][x - 1] + sat[y - 1][x - 1]
  ```

### Part 1 (`part1.py`)
Builds the `301 × 301` summed-area table and scans all `298 × 298` valid `3 × 3` squares in $O(N^2)$ time.

### Part 2 (`part2.py`)
Uses NumPy to build the grid and cumulative sums (`cumsum` along both axes), then vectorizes the inclusion-exclusion evaluation over all top-left positions for each square size `k` from `1` to `300`, running in $O(N^3)$ arithmetic operations in milliseconds.

## Results

- **Part 1**: `20,62`
- **Part 2**: `229,61,16`
