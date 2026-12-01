# Advent of Code 2015 - Day 9: All in a Single Night

## Problem Summary

Given the pairwise distances between a set of locations (an undirected complete weighted graph), Santa must visit every location exactly once, starting and ending at any two different locations:

- **Part 1**: Find the shortest total route distance (shortest Hamiltonian path).
- **Part 2**: Find the longest total route distance (longest Hamiltonian path).

## Approach

Parse each line of the form `<A> to <B> = <d>` into a symmetric distance lookup dictionary `dist[(a, b)] = dist[(b, a)] = d` and collect the unique location names.

Because the input contains only 8 locations ($8! = 40{,}320$ permutations), we can exhaustively evaluate every ordering using `itertools.permutations` and sum the edge weights between consecutive cities along each route:

- `part1.py` takes the `min` over all permutation route lengths (`117`).
- `part2.py` takes the `max` over all permutation route lengths (`909`).

## Usage

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2015/9/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2015/9/part2.py
```
