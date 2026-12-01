# Advent of Code 2023 - Day 23: A Long Walk

## Problem Summary

Given a grid of forest (`#`), paths (`.`), and directional slopes (`^`, `v`, `<`, `>`), find the longest simple path (never visiting any tile twice) from the single `.` tile in the top row to the single `.` tile in the bottom row.

- **Part 1**: Stepping onto a slope forces the next step to go in the slope's direction.
- **Part 2**: Slopes are treated as normal path tiles (`.`).

## Approach

Most walkable tiles in the `141×141` grid form long, unbranching corridors of degree 2. Compressing the grid into a weighted graph over only the start, goal, and junction tiles (walkable tiles with at least 3 walkable neighbors) dramatically reduces the search space.

### Part 1 ([part1.py](part1.py))

1. Identify all junction tiles plus `start` and `goal`.
2. From each node, walk along each valid outgoing corridor respecting slope directions until reaching another node, recording a weighted directed edge.
3. Run a bitmask DFS from `start` to `goal` to find the maximum simple path length.

- **Answer**: `2074`

### Part 2 ([part2.py](part2.py))

1. Contract the grid into an undirected weighted graph of junctions (treating all non-`#` tiles as walkable).
2. Reduce the degree-1 `start` and `goal` nodes immediately: any valid path must begin by walking from `start` to its unique neighbor and must end as soon as it reaches `goal`'s unique neighbor (leaving that neighbor would make returning to reach `goal` impossible).
3. Run a branch-and-bound bitmask DFS with edges ordered by descending weight, pruning whenever `dist + max_edge[u] + sum(max_edge[v] for unvisited v != goal) <= best`. This upper bound is exact because every remaining edge leaves either the current node or a distinct unvisited non-goal node, and runs in ~1.3s in pure Python.

- **Answer**: `6494`
