# 2016 Day 24: Air Duct Spelunking

## Problem Summary

Given an ASCII grid representing an air duct maze (`#` walls, `.` open passages, and numbered points of interest `0`–`7`), a robot starts at `0` and moves orthogonally one step at a time.

- **Part 1**: Find the fewest steps required to start at `0` and visit every other numbered location at least once.
- **Part 2**: Find the fewest steps required to start at `0`, visit every other numbered location at least once, and return to `0`.

## Approach

1. **All-Pairs Shortest Paths (BFS)**: Locate every numbered point on the grid and run a Breadth-First Search from each one to compute exact shortest-path distances between every pair of numbered points.
2. **Traveling Salesperson Search**:
   - Because there are only 7 non-`0` locations (`7! = 5,040` orderings), we can evaluate every permutation of the remaining locations starting from `0` using the precomputed pairwise distance matrix.
   - **Part 1** (`part1.py`): Minimizes the open path distance `0 -> p_1 -> ... -> p_k`.
   - **Part 2** (`part2.py`): Minimizes the closed tour distance `0 -> p_1 -> ... -> p_k -> 0`.

## Answers

- **Part 1**: `456`
- **Part 2**: `704`
