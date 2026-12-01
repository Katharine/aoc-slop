# Advent of Code 2022 Day 14: Regolith Reservoir

## Overview

The puzzle input describes solid rock structures in a 2D vertical cave slice as polylines of horizontal and vertical segments. Sand pours one unit at a time from `(500, 0)`, repeatedly stepping down `(x, y + 1)`, down-left `(x - 1, y + 1)`, or down-right `(x + 1, y + 1)` until all three positions are blocked, at which point the unit of sand comes to rest.

## Solution Approach

### Parsing

Each rock path is expanded into its constituent integer grid coordinates and stored in a `set[tuple[int, int]]` of blocked cells, while tracking the maximum `y` coordinate (`max_y`) of all rock tiles.

### Path-Stack Simulation

Because the sand trajectory before a grain's resting cell is unaffected when that grain settles, we maintain a stack `path` initialized to `[(500, 0)]` rather than restarting every grain from the source:

- Peek at the top cell `(x, y)` and attempt to push `(x, y + 1)`, `(x - 1, y + 1)`, or `(x + 1, y + 1)` if unblocked.
- If none of the three moves is available, mark `(x, y)` as blocked, pop it from `path`, and increment the resting sand count. The next iteration immediately resumes from the previous cell along the fall path.

This runs in time linear in the number of settled sand units.

### Part 1 ([`part1.py`](part1.py))

Once the active grain reaches `y > max_y`, it has fallen past the lowest rock structure and will fall forever into the abyss, so the simulation terminates and returns the count of settled grains.

- **Answer**: `763`

### Part 2 ([`part2.py`](part2.py))

An infinite horizontal floor is added at `floor_y = max_y + 2`. Any cell at `y == floor_y - 1` cannot move further down and settles immediately. The simulation continues until `(500, 0)` itself settles and is popped from `path`, blocking the source.

- **Answer**: `23921`
