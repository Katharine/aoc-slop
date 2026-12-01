# 2025 Day 1: Secret Entrance

## Problem Summary

A safe dial has numbers `0` through `99` arranged in a circle and starts pointing at `50`. The puzzle input lists a sequence of rotations (`L<d>` to turn left toward lower numbers, `R<d>` to turn right toward higher numbers).

## Part 1 (`part1.py`)

Simulate the dial position after each rotation using modular arithmetic (`(pos ± d) % 100`) and count how many times the dial lands on `0` at the end of a rotation.

- **Complexity**: $O(N)$ time, $O(1)$ space.
- **Answer**: `1102`

## Part 2 (`part2.py`)

Under password method `0x434C49434B` ("CLICK"), count every individual click that lands on `0`, both during and at the end of each rotation.

For a dial at position $p \in [0, 99]$ rotating by distance $d$:
- **Right (`R`)**: counts multiples of `100` in $[p + 1, p + d]$, which is `(pos + d) // 100 - pos // 100`.
- **Left (`L`)**: counts multiples of `100` in $[p - d, p - 1]$, which is `(pos - 1) // 100 - (pos - d - 1) // 100`.

This handles multi-revolution rotations (e.g., `R1000`) and boundary cases (starting at `0` or ending at `0`) in $O(1)$ per instruction, and was cross-checked against a click-by-click simulation.

- **Complexity**: $O(N)$ time, $O(1)$ space.
- **Answer**: `6175`
