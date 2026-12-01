# Advent of Code 2019 - Day 19: Tractor Beam

## Problem Summary

We are given an Intcode program controlling a drone system that accepts two non-negative integer inputs (`X`, `Y`) and outputs `1` if the coordinate is affected by the tractor beam or `0` otherwise.

## Part 1 (`part1.py`)

Count how many points in the `50x50` grid (`0 <= X < 50`, `0 <= Y < 50`) are affected by the tractor beam.

- **Approach**: Run a fresh instance of the full Intcode computer (supporting position, immediate, and relative addressing modes and arbitrary sparse memory) for each `(X, Y)` coordinate in `range(50) x range(50)` and sum the binary outputs.
- **Answer**: `176`

## Part 2 (`part2.py`)

Find the `100x100` axis-aligned square closest to the emitter `(0, 0)` that fits completely inside the tractor beam, and compute `X * 10000 + Y` for its top-left corner `(X, Y)`.

- **Approach**: Because the tractor beam forms a convex cone radiating down and to the right from `(0, 0)`, its left boundary `x_left(y)` is non-decreasing with `y`. Tracking the bottom-left corner `(x, y)` along the left edge as `y` increases from `99` upward:
  1. Advance `x` until `(x, y)` is inside the beam.
  2. Check whether the opposite top-right corner `(x + 99, y - 99)` is also inside the beam.
  3. The first `(x, y)` where both corners lie inside the beam gives the closest `100x100` square with top-left corner `(x, y - 99)`.
- **Verification**: Verified against the `10x10` example (`(25, 20)` -> `250020`), checked all four edges of the resulting `100x100` square, and confirmed shifting left or up fails.
- **Result**: Top-left corner `(675, 1081)` found in 3,233 Intcode queries.
- **Answer**: `6751081`
