# Advent of Code 2024 - Day 13: Claw Contraption

## Problem Summary

Each claw machine has two buttons, `A` (costing 3 tokens per press, moving by `(ax, ay)`) and `B` (costing 1 token per press, moving by `(bx, by)`), and a prize at `(px, py)`. The goal is to find the minimum total tokens required to win all winnable prizes.

## Approach

Each machine defines a 2×2 system of linear equations over non-negative integers `a` and `b`:

```text
a * ax + b * bx = px
a * ay + b * by = py
```

When the determinant `det = ax * by - ay * bx` is non-zero (which holds for all 320 machines in the input), Cramer's rule gives the unique rational solution:

```text
a = (px * by - py * bx) / det
b = (ax * py - ay * px) / det
```

A machine is winnable if and only if `det` evenly divides both numerators and both `a` and `b` are non-negative integers (also `<= 100` in Part 1). Using Python's arbitrary-precision integer arithmetic avoids all floating-point rounding issues.

- **Part 1** (`part1.py`): Solves each machine using exact integer Cramer's rule (with a bounded collinear fallback) under the 100-press-per-button cap and sums `3 * a + b` across winnable machines. Answer: `29598`.
- **Part 2** (`part2.py`): Adds `10_000_000_000_000` to each prize's `X` and `Y` coordinates, removes the 100-press cap, and applies the same exact integer Cramer's rule in $O(1)$ per machine. Answer: `93217456941970`.

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2024/13/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2024/13/part2.py
```
