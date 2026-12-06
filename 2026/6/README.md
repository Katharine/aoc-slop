# 2026 Day 6: Obscured Airfield

## Part 1

The puzzle input defines an undirected adjacency list of a $41 \times 41$ square grid graph ($1681$ lights).

In `part1.py`:
1. `parse_graph` builds the undirected adjacency map from each `u-v1,v2,...` line.
2. `unfold_grid` recovers the $N \times N$ grid coordinates:
   - Picks a corner node (degree `2`) as `(0, 0)` and walks along boundary nodes (degree $\le 3$) until the adjacent corner to form row `0`.
   - Builds each subsequent row `r` by stepping from `(r - 1, 0)` to its unique unplaced neighbor `(r, 0)`, then finding `(r, c)` as the unique unplaced common neighbor of `(r - 1, c)` and `(r, c - 1)`.
   - Verifies that all grid dimensions and edges match the input graph.
3. Returns the center cell `grid[N // 2][N // 2]`, yielding `827`.

## Part 2

Given three anchor lights (`1`, `2`, and `3`) and their target Cartesian coordinates (`(47, 30)`, `(29, 59)`, `(56, 35)`), the grid must be oriented via a rigid transformation (rotation/reflection and translation).

In `part2.py`:
1. Reuses `parse_graph` and `unfold_grid` to obtain `(r, c)` coordinates for every light.
2. `solve_affine_3pts` solves the exact 2D affine transformation `(r, c) -> (x, y)` over `fractions.Fraction` from the three non-collinear anchor points, and asserts orthogonality with unit grid spacing.
3. Evaluates the transformation at light `2026`, yielding `43,36`.
