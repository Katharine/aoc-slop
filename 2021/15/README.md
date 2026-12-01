# Advent of Code 2021 - Day 15: Chiton

## Problem Summary

Given a 2D grid of positive integer risk levels (`1`–`9`), find the minimum total risk of a 4-directionally connected path from the top-left corner `(0, 0)` to the bottom-right corner `(rows - 1, cols - 1)`. The starting cell's risk is not counted unless re-entered.

## Solutions

### Part 1 ([part1.py](part1.py))

Model the grid as a directed weighted graph where moving into any orthogonally adjacent cell `(nr, nc)` incurs cost `grid[nr][nc]`. Because all edge weights are positive and optimal paths may move up or left as well as down or right, we use **Dijkstra's algorithm** with a binary min-heap (`heapq`), stopping as soon as the bottom-right cell is popped.

- **Answer**: `717`

### Part 2 ([part2.py](part2.py))

The full cavern is a `5 x 5` tiling of the original grid (`500 x 500` total cells). For a cell at `(r, c)` in tile `(r // br, c // bc)`, its risk level increases by `(r // br) + (c // bc)` relative to `base[r % br][c % bc]`, wrapping values above `9` back to `1`:

```python
risk = (base[r % br][c % bc] - 1 + (r // br) + (c // bc)) % 9 + 1
```

We precompute the expanded grid as a flat 1D array and run **Dijkstra's algorithm** (`heapq`) over flattened cell indices from `0` to `rows * cols - 1`.

- **Answer**: `2993`
