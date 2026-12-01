# 2025 Day 9: Movie Theater

## Part 1

Given a list of red tile coordinates `(x, y)` on a tile grid, we need the largest area of an axis-aligned rectangle using any two red tiles as opposite corners.

Since tiles are discrete grid cells, the area of the rectangle between `(x1, y1)` and `(x2, y2)` is:

`(|x1 - x2| + 1) * (|y1 - y2| + 1)`

With 496 red tiles, checking all $O(N^2)$ pairs directly in [part1.py](part1.py) immediately yields the maximum area: **`4776100539`**.

## Part 2

In Part 2, consecutive red tiles (wrapping around) are connected by axis-aligned lines of green tiles, forming a closed rectilinear loop, and all tiles inside the loop are also green. Any chosen rectangle must still use two red tiles as opposite corners, but every tile inside the rectangle must be red or green.

Although the raw coordinates span roughly $0 \dots 10^5$, there are only ~250 distinct `x` and ~250 distinct `y` coordinates. In [part2.py](part2.py), we apply **gap-preserving coordinate compression**:

1. For each axis (`x` and `y`), sort the unique vertex coordinates `v` and build compressed slots containing each exact coordinate `[v, v]` and—whenever `next_v > v + 1`—a single slot representing the open gap `[v + 1, next_v - 1]`, plus one exterior padding slot on each end.
2. Rasterize the loop edges onto this compact (~500 × 500) grid and run a BFS flood fill from the outer corner `(0, 0)` to mark all exterior cells. Because the compressed intervals partition $\mathbb{Z}$ consecutively with no skipped integers, 4-connectivity on the compressed grid is exact.
3. Build a 2D prefix sum table over the exterior cells so any candidate rectangle between two red tiles can be tested in $O(1)$ time (valid iff its exterior cell count is `0`).

Checking all $O(N^2)$ pairs of red tiles finds the largest valid rectangle with area **`1476550548`**.
