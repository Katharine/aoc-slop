# Advent of Code 2018 — Day 6: Chronal Coordinates

## Part 1

Given a set of integer coordinates, each integer grid location `(x, y)` belongs to whichever input coordinate has the strictly smallest Manhattan distance to it (ties belong to no coordinate). We want the largest finite area.

Let `[min_x, max_x] × [min_y, max_y]` be the bounding box of all input coordinates. For any point outside this bounding box, moving it orthogonally toward the bounding box decreases its Manhattan distance to *every* input coordinate by the exact same amount. Consequently:

- A coordinate's Voronoi region is infinite if and only if it owns at least one point on the boundary of the bounding box.
- Every finite Voronoi region is completely contained within the bounding box.

`part1.py` evaluates Manhattan distances across the bounding box in vectorized NumPy arrays, marks any coordinate appearing on the four edges as infinite, and returns the maximum area among the remaining coordinates.

- **Answer**: `3449`

## Part 2

We need the number of integer locations `(x, y)` whose sum of Manhattan distances to all input coordinates is strictly less than `10000`.

Because Manhattan distance separates into independent 1D sums,

$$D(x, y) = f(x) + g(y) = \sum_i |x - x_i| + \sum_i |y - y_i|,$$

any point outside the bounding box by more than `limit // n + 1` in either `x` or `y` is guaranteed to have `f(x) >= limit` or `g(y) >= limit`. `part2.py` computes the 1D arrays `f(x)` and `g(y)` over the padded ranges, filters to values `< limit`, and counts all pairs with `f(x) + g(y) < limit`.

- **Answer**: `44868`
