# 2022 Day 24: Blizzard Basin

## Overview

We navigate a valley surrounded by walls (`#`), moving one cell up, down, left, right, or waiting in place each minute while avoiding blizzards (`^`, `v`, `<`, `>`). Blizzards move one step per minute in their direction and wrap around the interior of the valley (width $W = C - 2$, height $H = R - 2$).

## Key Insight

Because blizzards never change direction and wrap independently along their row or column, we do not need to simulate or store blizzard grids for every minute. For any interior cell $(r, c)$ with 0-indexed interior coordinates $i_r = r - 1$ and $i_c = c - 1$, it contains a blizzard at minute $t$ if and only if:

- `grid[1 + (ir - t) % H][c] == 'v'`
- `grid[1 + (ir + t) % H][c] == '^'`
- `grid[r][1 + (ic - t) % W] == '>'`
- `grid[r][1 + (ic + t) % W] == '<'`

This gives an $O(1)$ occupancy check at any coordinate and time.

## Part 1 (`part1.py`)

We run a level-by-level breadth-first search (BFS) advancing minute by minute from the start `(0, 1)`. At each minute `t`, we maintain the set of all reachable positions (at most $H \cdot W + 2$ cells). From every reachable position at minute `t - 1`, we try waiting or stepping in the four cardinal directions, pruning walls and any interior cell occupied by a blizzard at minute `t`. The first minute `t` when the goal `(R - 1, C - 2)` is reached is the answer (`297`).

## Part 2 (`part2.py`)

We need the shortest time for three consecutive legs: `start -> goal -> start -> goal`. Because blizzards never enter the start or goal positions, waiting at either endpoint is always valid. Therefore, reaching the end of any leg as early as possible strictly dominates arriving later, so the optimal total time is simply the result of running three sequential BFS passes:

1. `t1 = bfs(start, goal, 0)`
2. `t2 = bfs(goal, start, t1)`
3. `t3 = bfs(start, goal, t2)`

This yields `856`.
