# Advent of Code 2018 - Day 23: Experimental Emergency Teleportation

## Part 1

Parse each nanobot's 3D position `(x, y, z)` and Manhattan signal radius `r`. Find the nanobot with the maximum `r`, then count all nanobots (including itself) whose Manhattan distance from that nanobot is `<= r`.

- Solution: [`part1.py`](part1.py)
- Answer: `906`

## Part 2

Find an integer coordinate `(x, y, z)` in range of the maximum number of nanobots, breaking ties by minimum Manhattan distance to `(0, 0, 0)`.

We solve this exactly using **octree branch-and-bound** (best-first search over power-of-two axis-aligned cubes):

1. Start with a power-of-two cube covering the bounding box of all nanobot signal regions (and the origin).
2. For any axis-aligned cube `[x0, x1] × [y0, y1] × [z0, z1]`, the minimum Manhattan distance from a nanobot `(bx, by, bz)` to the cube separates cleanly across axes:
   `dist1d(bx, x0, x1) + dist1d(by, y0, y1) + dist1d(bz, z0, z1)`.
   A nanobot contains at least one integer point in the cube iff this distance is `<= r`, giving an exact upper bound on the number of nanobots covering any single point in the cube.
3. Similarly, the minimum Manhattan distance from `(0, 0, 0)` to the cube is an exact lower bound on `|x| + |y| + |z|` for any point in the cube.
4. Pop cubes from a priority queue ordered by `(-upper_bound_bots, min_dist_to_origin, size)`. Subdivide non-unit cubes into 8 equal subcubes. The first unit cube (`size == 1`) popped is provably globally optimal.

- Solution: [`part2.py`](part2.py)
- Answer: `121493971`
