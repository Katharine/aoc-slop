# 2020 Day 3: Toboggan Trajectory

## Overview

We are given a 2D grid of open squares (`.`) and trees (`#`) that repeats infinitely to the right. Starting at the top-left corner `(0, 0)`, we follow a fixed integer slope `(right, down)` until stepping past the bottom of the grid, counting how many trees (`#`) we land on.

Because the pattern repeats horizontally with period `width = len(grid[0])`, the column index after each step wraps around via modulo:

```python
r += down
c = (c + right) % width
```

Each slope traversal runs in $O(H / \text{down})$ time and $O(1)$ extra space (where $H$ is the grid height).

## Part 1 (`part1.py`)

Traverse the map with slope `(right=3, down=1)` and count all `#` positions encountered.

- **Answer**: `262`

## Part 2 (`part2.py`)

Evaluate the same tree-counting helper across five slopes:
- `(1, 1)`
- `(3, 1)`
- `(5, 1)`
- `(7, 1)`
- `(1, 2)`

Return the product of the five tree counts using `math.prod`.

- **Answer**: `2698900776`
