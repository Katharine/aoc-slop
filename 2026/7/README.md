# Day 7: Lava Flows

## Problem Summary

We are given a list of 2D coordinate constraints relating named locations:

- `X is at cx,cy`: fixes `X = (cx, cy)`.
- `Y is dx,dy from X`: fixes `Y = X + (dx, dy)`.
- `Z is between X and Y`: fixes `Z = (X + Y) / 2` (equivalently `2*Z - X - Y = 0`).

Multiple instructions may mention the same location, and many instructions belong to unrelated or underconstrained components.

## Part 1

**Goal:** Find the coordinates of `SHOVEL`.

`SHOVEL` sits in a forward-resolvable dependency tree grounded at `at` rules. Iteratively propagating known coordinates forward across `at`, `from`, and `between` rules resolves `SHOVEL` directly to `11165,19104`.

- Implementation: [part1.py](part1.py)
- Answer: `11165,19104`

## Part 2

**Goal:** Find the coordinates of `X`.

Unlike `SHOVEL`, `X` belongs to a coupled component with cycles and fewer equations than total variables (636 equations over 732 variables in its connected component), so simple one-unknown-at-a-time substitution gets stuck before reaching `X`.

Because the `x` and `y` axes are completely independent linear systems sharing the same constraint structure, we model all 778 instructions as sparse linear equations over exact `fractions.Fraction` values and compute the reduced row echelon form (RREF) independently for each coordinate axis. Every variable whose RREF pivot row has a single non-zero entry is uniquely determined, yielding exact integer coordinates for `X` (`11999,14259`) as well as `SHOVEL` (`11165,19104`) with zero conflicts.

- Implementation: [part2.py](part2.py)
- Answer: `11999,14259`
