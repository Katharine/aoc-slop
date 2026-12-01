# Advent of Code 2021 - Day 17: Trick Shot

## Problem Summary

A probe launches from `(0, 0)` with an integer initial velocity `(vx, vy)` toward a rectangular target area `x=x1..x2, y=y1..y2`. On each step:

1. `x += vx` and `y += vy`
2. Drag moves `vx` by `1` toward `0`
3. Gravity decreases `vy` by `1`

For the puzzle input (`x=206..250, y=-105..-57`), both `x1 > 0` and `y2 < 0`.

## Bounds on Initial Velocity

- **`vx`**: Must satisfy `vx * (vx + 1) // 2 >= x1` (otherwise drag stops the probe before reaching `x1`) and `vx <= x2` (otherwise it overshoots on the very first step).
- **`vy`**: Must satisfy `vy >= y1` (otherwise it drops below `y1` on the first step) and `vy <= -y1 - 1` (any upward trajectory returns to `y = 0` with velocity `-vy - 1`, so `vy >= -y1` skips past `y1` on the next step).

Because `vx >= 0` throughout and `y` is strictly decreasing once `y < 0`, a simulation can stop as soon as `x > x2` or `y < y1`.

## Part 1 (`part1.py`)

Simulate all candidate initial velocities `(vx, vy)` within the bounds above, tracking the maximum `y` coordinate reached along every trajectory that lands inside the target area, and return the overall maximum.

*(Note: Since a triangular number `20 * 21 / 2 = 210` lies inside `[206, 250]`, the optimal `vy = -y1 - 1 = 104` is achievable, giving peak height `104 * 105 / 2 = 5460`.)*

- **Answer:** `5460`

## Part 2 (`part2.py`)

Using the exact same bounded search space and trajectory simulation, count every distinct `(vx, vy)` pair that lands within the target area on at least one step.

- **Answer:** `3618`
