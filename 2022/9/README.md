# 2022 Day 9: Rope Bridge

## Overview

Simulate a rope of knots on a 2D integer grid as the head follows a sequence of directional step commands (`R`, `L`, `U`, `D`), and count the distinct grid positions visited by the tail knot.

## Part 1 (`part1.py`)

With two knots (head and tail) starting at `(0, 0)`:

- For each motion command, move the head one step at a time in the given direction.
- Whenever the Chebyshev distance between the head and tail exceeds 1 (`max(|hx - tx|, |hy - ty|) > 1`), pull the tail by `(sign(hx - tx), sign(hy - ty))`. This handles both cardinal pulls (2 steps in one axis) and diagonal pulls (2 steps in one axis, 1 in the other).
- Track all tail coordinates in a set initialized with `(0, 0)`.

- **Answer:** `6098`

## Part 2 (`part2.py`)

Generalize the simulation from 2 knots to 10 knots (`0` through `9`), all starting at `(0, 0)`:

- After each single-step move of knot `0`, propagate the same pull rule sequentially from knot `i - 1` to knot `i` for `i = 1..9`.
- Because intermediate knots can move diagonally, a knot can end up `(±2, ±2)` away from its predecessor; the `(sign(px - cx), sign(py - cy))` update naturally steps it diagonally by `(±1, ±1)` to stay adjacent. If a knot does not move, subsequent knots cannot need to move either, so propagation can stop early.
- Record every position visited by the final knot (`knots[9]`).

- **Answer:** `2597`
