# Advent of Code 2016 — Day 15: Timing is Everything

## Problem Summary

A capsule dropped by pressing a button at integer time $t \ge 0$ reaches disc $i$ ($1$-indexed) at time $t + i$. Disc $i$ has $n_i$ positions, starts at position $p_i$ at $t = 0$, and advances by $1$ position modulo $n_i$ every second. For the capsule to pass through all discs, every disc must be at slot position $0$ when the capsule arrives:

$$
(p_i + t + i) \equiv 0 \pmod{n_i} \quad \forall i
$$

## Approach

This is a system of simultaneous linear congruences (Chinese Remainder Theorem). We solve it incrementally by sieving:

1. Initialize `t = 0` and `step = 1`.
2. For each disc $(i, n_i, p_i)$, advance `t += step` until `(p_i + t + i) % n_i == 0`.
3. Update `step = math.lcm(step, n_i)` so subsequent steps preserve all previously satisfied discs.

Because we start at $t = 0$ and advance by the least common multiple of the satisfied moduli, the first match found at each stage is guaranteed to be the smallest non-negative solution.

### Part 1 ([part1.py](part1.py))

Parse the discs from the puzzle input and run the incremental CRT solver directly.

- **Answer**: `148737`

### Part 2 ([part2.py](part2.py))

Append an additional disc one second below the last disc (`Disc #7` with `11` positions starting at position `0`) and run the same solver.

- **Answer**: `2353212`
