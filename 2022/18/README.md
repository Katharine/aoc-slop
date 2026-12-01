# 2022 Day 18: Boiling Boulders

## Problem Summary

We are given a set of `1x1x1` lava cubes at integer `(x, y, z)` coordinates on a 3D grid.

- **Part 1**: Compute the total surface area of the lava droplet (all cube faces not adjacent to another lava cube).
- **Part 2**: Compute the exterior surface area only—excluding faces bordering trapped internal air pockets that cannot be reached by water/steam moving orthogonally from the outside.

## Solution

### Part 1 ([`part1.py`](part1.py))

Store all lava cube coordinates in a hash set. For each cube `(x, y, z)`, check its 6 orthogonal neighbors (`±1` along each axis) and count how many are not in the set.

- **Answer**: `3550`

### Part 2 ([`part2.py`](part2.py))

Perform a 3D breadth-first flood fill of exterior air within the droplet's bounding box padded by 1 unit on all six sides (`[min_x - 1, max_x + 1] × [min_y - 1, max_y + 1] × [min_z - 1, max_z + 1]`). Starting from the corner `(min_x - 1, min_y - 1, min_z - 1)`:

- Whenever an orthogonal neighbor is a lava cube, increment the exterior surface area counter (each reachable air-to-lava adjacency corresponds to one exterior face).
- Whenever an orthogonal neighbor is an unvisited air cell within the padded bounding box, mark it visited and enqueue it.

Internal air pockets are never reached by the flood fill and are therefore excluded.

- **Answer**: `2028`
