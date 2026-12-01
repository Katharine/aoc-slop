# Advent of Code 2024 - Day 10: Hoof It

## Problem Summary

Given a 2D topographic map of heights `0` through `9`, a valid hiking trail starts at a trailhead (`0`), ends at height `9`, and moves orthogonally (up, down, left, right) while increasing by exactly `1` at each step.

## Part 1 (`part1.py`)

Each trailhead's **score** is the number of distinct `9`-height positions reachable from it via valid hiking trails.

- For every `0` cell, run a breadth-first search (BFS) stepping only to orthogonal neighbors whose height equals `current_height + 1`.
- Track visited coordinates per trailhead and collect all reached `9` coordinates in a set.
- Sum the sizes of those sets across all trailheads.

**Answer:** `717`

## Part 2 (`part2.py`)

Each trailhead's **rating** is the total number of distinct hiking trails starting at that trailhead and ending at any `9`.

- Because trail heights strictly increase from `0` to `9`, the reachable transitions form a directed acyclic graph (DAG).
- Use memoized depth-first search (`functools.cache`) where `ways(r, c)` returns `1` for height `9` cells and otherwise returns the sum of `ways(nr, nc)` over orthogonal neighbors with height `h + 1`.
- Sum `ways(r, c)` over all `0` cells.

**Answer:** `1686`
