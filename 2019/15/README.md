# 2019 Day 15: Oxygen System

## Problem Summary

An Intcode program controls a remote repair droid navigating an unknown 2D grid. Each loop iteration takes a movement command (`1` = north, `2` = south, `3` = west, `4` = east) and outputs a status code (`0` = hit wall and stayed put, `1` = moved onto open space, `2` = moved onto the oxygen system).

- **Part 1**: Find the fewest movement commands needed to reach the oxygen system from the droid's starting position `(0, 0)`.
- **Part 2**: Once the oxygen system is repaired, oxygen spreads orthogonally to adjacent open tiles every minute. Find how many minutes it takes to fill the entire reachable area.

## Approach

### Exploration (`part1.py`)

We run a full Intcode virtual machine (`IntcodeVM`) with sparse memory and relative-base addressing, and explore the entire reachable area using **depth-first search (DFS) with backtracking** on a single VM instance:

- From the current cell `(x, y)`, try each of the 4 cardinal directions leading to an unvisited coordinate `(nx, ny)`.
- Send the movement command to the VM and record the returned status in `grid[(nx, ny)]`.
- If the droid moved (`status != 0`), record the oxygen system position if `status == 2`, recursively explore from `(nx, ny)`, and then send the opposite movement command (`1 ↔ 2`, `3 ↔ 4`) to backtrack to `(x, y)`.

This avoids cloning VM memory states while still discovering every reachable open cell and bounding wall in a single pass.

### Part 1 — Shortest Path (`part1.py`)

With the full grid mapped, run a **breadth-first search (BFS)** from `(0, 0)` to the oxygen system's coordinates over open cells (`status != 0`). As an extra sanity check, the resulting command sequence is replayed on a fresh `IntcodeVM` instance to confirm it reaches status `2`.

- **Answer**: `246`

### Part 2 — Oxygen Fill Time (`part2.py`)

Reusing the same DFS exploration from `part1.py`, run a **BFS starting from the oxygen system** across all reachable open cells. The maximum BFS distance is the number of minutes required for oxygen to reach the farthest open tile and fill the entire region.

- **Answer**: `376`
