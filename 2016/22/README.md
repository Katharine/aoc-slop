# Advent of Code 2016 — Day 22: Grid Computing

## Problem Summary

We are given the `df`-style disk usage output for a 2D grid of storage nodes (`/dev/grid/node-x{x}-y{y}`), with each node's `Size`, `Used`, and `Avail` capacity in terabytes.

- **Part 1**: Count the number of ordered *viable pairs* `(A, B)` (`A != B`) where node `A` is non-empty (`Used > 0`) and `A.Used <= B.Avail`.
- **Part 2**: Find the fewest number of adjacent data-move steps required to move the goal data starting at `(max_x, 0)` to the directly accessible node `(0, 0)`.

## Solution

### Part 1 ([`part1.py`](part1.py))

Parse each node's `(x, y, size, used, avail)` with a regular expression and count all distinct pairs `(i, j)` where `used[i] > 0` and `used[i] <= avail[j]`.

- **Answer**: `892`

### Part 2 ([`part2.py`](part2.py))

Inspecting the grid reveals the classic sliding-puzzle structure:

- Exactly one node is initially empty (`(7, 17)`, `92T` available).
- All 893 normal nodes have `Used <= 73T` and `Size >= 85T`, so any normal node's data fits into any empty normal node, while no two normal payloads can share a single node (`2 * 64T > 94T`).
- The remaining 32 nodes are oversized, nearly full nodes (`Used >= 490T`) forming a horizontal wall at `y = 7, x = 5..36` that can neither send nor receive data.

Thus every valid move shifts an adjacent normal node's data into the empty slot (equivalently moving the empty space `_` around walls and swapping with the goal data `G`). [`part2.py`](part2.py) solves this generally using A\* search over the state `(goal_x, goal_y, empty_x, empty_y)` with the admissible heuristic:

- `0` when `goal == (0, 0)`, otherwise `(manhattan(empty, goal) - 1) + 1 + 3 * (goal_x + goal_y - 1)`.

For this input, moving the empty slot from `(7, 17)` around the wall at `x = 4` to `(35, 0)` takes `3 + 17 + 31 = 51` steps, followed by `1` step to shift `G` to `(35, 0)` and `35 * 5 = 175` steps to walk `G` across row `0` to `(0, 0)`, totaling `227` steps.

- **Answer**: `227`
