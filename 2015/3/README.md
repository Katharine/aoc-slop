# Advent of Code 2015 - Day 3: Perfectly Spherical Houses in a Vacuum

## Problem Summary

Santa delivers presents across an infinite 2D grid of houses by following a sequence of directional moves (`^` north, `v` south, `>` east, `<` west), starting at `(0, 0)`.

- **Part 1**: Count how many unique houses receive at least one present from Santa.
- **Part 2**: Santa and Robo-Santa both start at `(0, 0)` and alternate following the instructions. Count how many unique houses receive at least one present from either of them.

## Solution

Both parts simulate the movement on a 2D integer grid using a `set` of `(x, y)` coordinates initialized with `{(0, 0)}`:

- [`part1.py`](part1.py): Tracks a single `(x, y)` position, updates it for each character in the input, and inserts every visited coordinate into the set. The answer is the final set size (`2081`).
- [`part2.py`](part2.py): Tracks two `[x, y]` positions (`positions[0]` for Santa and `positions[1]` for Robo-Santa), updating `positions[i % 2]` on step `i` and adding the resulting coordinate to the shared `visited` set. The answer is the final set size (`2341`).

Both run in $O(n)$ time and $O(n)$ space, where $n$ is the length of the input string.
