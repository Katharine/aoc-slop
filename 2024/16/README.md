# 2024 Day 16: Reindeer Maze

## Overview

Navigate a grid maze from `S` (starting facing East) to `E` with weighted moves:
- Moving forward 1 tile into a non-wall cell costs `1`.
- Rotating 90° clockwise or counterclockwise in place costs `1000`.

## Part 1 (`part1.py`)

Model the maze as a weighted directed graph over `(row, col, direction)` states and run Dijkstra's algorithm starting from `(start_row, start_col, East)` at cost `0`. The first time any `(end_row, end_col, direction)` state is popped from the priority queue gives the minimum possible score.

- **Answer:** `90460`

## Part 2 (`part2.py`)

Run Dijkstra's algorithm to completion while recording all optimal predecessors (`preds[v]`) for every state `v` whenever a transition achieves an equal or strictly lower cost. After finding the minimum end cost across all four orientations at `E`, perform a breadth-first traversal backward through `preds` from every optimal end state and count the number of distinct `(row, col)` tiles visited.

- **Answer:** `575`
