# Advent of Code 2019 - Day 18: Many-Worlds Interpretation

## Problem Summary

Given an underground vault map containing walls (`#`), open passages (`.`), entrance(s) (`@`), lowercase keys (`a`–`z`), and uppercase doors (`A`–`Z`) unlocked by the matching keys, find the minimum number of steps needed to collect all keys.

- **Part 1**: A single explorer starts at `@` and must collect all 26 keys.
- **Part 2**: The 3×3 center around `@` is replaced with four separate entrances (`@#@` / `###` / `@#@`), splitting the map into four vaults explored by four remote-controlled robots (moving one robot at a time, with keys unlocking doors across all vaults).

## Solution Approach

### 1. POI Graph Compression

Rather than running search directly on the 81×81 grid, we compress the grid into a graph of **points of interest (POIs)** consisting of all entrance(s) `@` and keys `a`–`z`.

From each POI, a BFS finds all direct paths to other POIs without passing through any intermediate POI, tracking the bitmask of doors encountered along the way. To remain exact even on grids with cycles (where multiple paths between two POIs may trade off distance against door requirements), the BFS retains all Pareto-optimal `(doors_mask, distance)` pairs per cell, pruning any state dominated by an earlier visit whose door mask is a subset of the new door mask.

### 2. Part 1 (`part1.py`)

We run Dijkstra's algorithm over states `(current_poi, collected_keys_bitmask)`:
- From `(u, mask)`, we traverse any direct edge `(u -> v, dist, doors_mask)` where `(doors_mask & mask) == doors_mask`, updating the key mask with `key_bit[v]`.
- Because passing through an already-collected POI decomposes into consecutive POI-to-POI edges, this search is exact for arbitrary grids and runs in ~0.08s on the puzzle input.

**Answer**: `3866`

### 3. Part 2 (`part2.py`)

After patching the 3×3 center into four entrances (when a single `@` is present), we build the same POI graph across all four vaults and run Dijkstra's algorithm over states `((pos_0, pos_1, pos_2, pos_3), collected_keys_bitmask)`:
- At each state, a robot only needs to move directly to a reachable **uncollected** key (stopping before walking past any other uncollected key).
- Reachable uncollected keys and their shortest distances from `(pos_i, mask)` are computed via a mini-Dijkstra on the tiny POI graph of robot `i`'s vault and memoized by `(pos_i, mask & vault_relevant_mask[i])`, where `vault_relevant_mask[i]` contains only the keys and doors present in vault `i`.
- This finds the exact shortest 4-robot schedule in ~0.07s on the puzzle input.

**Answer**: `1842`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2019/18/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2019/18/part2.py
```
