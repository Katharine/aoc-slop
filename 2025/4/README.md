# Advent of Code 2025 — Day 4: Printing Department

## Overview

The puzzle input is a 2D grid of rolls of paper (`@`) and empty spaces (`.`). A forklift can access a roll of paper if fewer than 4 of its 8 adjacent cells (orthogonal and diagonal) contain rolls of paper.

## Part 1 (`part1.py`)

Iterate over every cell in the grid. For each `@`, count how many of its up to 8 in-bounds neighbors are also `@`. Count all `@` cells with fewer than 4 neighbors.

- **Time Complexity**: $O(R \cdot C)$
- **Answer**: `1540`

## Part 2 (`part2.py`)

When an accessible roll is removed, its neighbors lose an adjacent roll and may themselves drop below 4 neighbors and become removable. Because removing a roll only ever decreases neighbor counts, the final set of removed rolls is order-independent (the complement of the 4-core of the 8-neighbor grid graph).

We solve this via BFS peeling in linear time:
1. Precompute the neighbor count (`deg`) for every `@` cell and enqueue all `@` cells with `deg < 4`, marking them removed.
2. Pop cells from the queue, incrementing the removed count, and decrement `deg` for each unremoved `@` neighbor. Whenever a neighbor's degree drops below 4, mark it removed and push it to the queue.

- **Time Complexity**: $O(R \cdot C)$
- **Answer**: `8972`
