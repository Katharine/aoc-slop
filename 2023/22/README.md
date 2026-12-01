# Advent of Code 2023 - Day 22: Sand Slabs

## Problem Summary

We are given a snapshot of axis-aligned 3D sand bricks falling straight down toward the ground at `z = 0`. Bricks never rotate and come to rest on the ground (`z = 1`) or on the first brick directly beneath them.

- **Part 1**: Count how many bricks can be safely disintegrated individually without causing any other brick to fall.
- **Part 2**: For each brick, count how many other bricks would fall in a chain reaction if that brick were disintegrated, and sum these counts over all bricks.

## Approach

### Settling and Support Graph

Because bricks start disjoint and move only downward along `z`, any brick that can support another brick must start at a strictly lower `z`. Sorting all bricks in ascending order of their minimum `z` coordinate lets us settle them in a single pass:

1. Maintain a 2D height map `top[(x, y)] = (z_top, brick_idx)` tracking the highest occupied `z` and owning brick at each `(x, y)` column.
2. For each brick covering `(x, y)` footprint `cells`, compute `support_z = max(top[c][0] for c in cells)` (or `0` if empty).
3. Any brick owning a column in `cells` with height equal to `support_z` (when `support_z > 0`) directly supports the current brick. Record these directed edges in `supports` and `supported_by`.
4. Update `top[c] = (support_z + height, brick_idx)` for all `c in cells`.

### Part 1 (`part1.py`)

A brick `i` is safe to disintegrate if and only if every brick resting on it has at least one other supporting brick:

```python
all(len(supported_by[above]) >= 2 for above in supports[i])
```

- **Answer**: `405`

### Part 2 (`part2.py`)

Disintegrating brick `start` triggers a chain reaction on the support DAG: a non-ground brick falls if and only if all of its supporting bricks have fallen (or been disintegrated). Starting from `fallen = {start}`, run a BFS along `supports` edges, adding any brick `v` to `fallen` once `supported_by[v].issubset(fallen)`. Each brick's chain-reaction count is `len(fallen) - 1`, and the answer is the sum across all bricks.

- **Answer**: `61297`
