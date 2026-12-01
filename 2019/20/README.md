# 2019 Day 20: Donut Maze

## Problem Overview

We are given an ASCII donut-shaped maze consisting of walls (`#`), open passages (`.`), and two-letter portal labels placed along both the outer boundary and the inner hole boundary.

- **Part 1**: Find the shortest number of steps from the open tile adjacent to `AA` to the open tile adjacent to `ZZ`, where stepping between matching portal labels costs 1 step.
- **Part 2**: Portals are recursive—inner portals descend one level deeper (`level + 1`) and outer portals ascend one level outward (`level - 1`). At `level 0`, only `AA` and `ZZ` are active (all other outer portals are blocked); at `level > 0`, `AA` and `ZZ` are blocked. Find the shortest path from `(AA, 0)` to `(ZZ, 0)`.

## Solution

### Portal Parsing

Every two-letter label is read left-to-right (horizontal) or top-to-bottom (vertical) and associated with its adjacent `.` tile:
- Horizontal pair at `(r, c)` and `(r, c+1)` connects to `(r, c-1)` or `(r, c+2)`.
- Vertical pair at `(r, c)` and `(r+1, c)` connects to `(r-1, c)` or `(r+2, c)`.

For Part 2, outer vs. inner portals are distinguished using the bounding box `(min_r, max_r, min_c, max_c)` of all `#`/`.` maze tiles: a portal tile lies on the outer edge if `r in (min_r, max_r)` or `c in (min_c, max_c)`.

### Part 1 (`part1.py`)

Run a standard unweighted BFS on the 2D grid starting at `AA`. From any `.` tile, transitions include its 4-directional `.` neighbors plus its matching portal partner (if present), each costing 1 step.

- **Answer**: `522`

### Part 2 (`part2.py`)

First compress the 2D maze into a weighted portal graph by running a 2D BFS from each portal tile (including `AA` and `ZZ`) to find the shortest walking distances to all other reachable portal tiles within a single layer.

Then run Dijkstra's algorithm over `(portal_tile, level)` states starting from `(AA, 0)`:
- Walking from `pos` to `ZZ` at `level == 0` reaches the goal `(ZZ, 0)` at cost `dist + step_dist`.
- Walking from `pos` to a portal tile `nxt` and warping through it transitions to `(partner[nxt], level + delta)` at cost `dist + step_dist + 1`, skipping transitions where `level + delta < 0`.

- **Answer**: `6300`
