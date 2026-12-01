# Advent of Code 2020 - Day 12: Rain Risk

## Problem Summary

We process a sequence of navigation instructions consisting of an action (`N`, `S`, `E`, `W`, `L`, `R`, `F`) and an integer value, and compute the ship's final Manhattan distance (`|east| + |north|`) from its starting origin.

## Approach

Both parts use complex numbers to represent 2D positions and direction/offset vectors, where the real axis points East and the imaginary axis points North. Because all rotation angles are multiples of 90°, rotating counter-clockwise (`L`) by `d` degrees is multiplying by `1j ** (d // 90)` and rotating clockwise (`R`) by `d` degrees is multiplying by `(-1j) ** (d // 90)`.

### Part 1 ([`part1.py`](part1.py))
- Track the ship's position `pos = 0 + 0j` and unit facing vector `facing = 1 + 0j` (East).
- `N`/`S`/`E`/`W` shift `pos` directly along the corresponding axis.
- `L`/`R` rotate `facing` by multiples of 90°.
- `F` advances `pos` by `facing * value`.
- Answer: **`1956`**.

### Part 2 ([`part2.py`](part2.py))
- Track the ship's position `pos = 0 + 0j` and a relative waypoint vector `waypoint = 10 + 1j` (10 East, 1 North).
- `N`/`S`/`E`/`W` shift `waypoint` directly.
- `L`/`R` rotate `waypoint` around the ship (i.e., multiply the relative vector by powers of `±1j`).
- `F` moves the ship to the waypoint `value` times (`pos += waypoint * value`).
- Answer: **`126797`**.

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2020/12/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2020/12/part2.py
```
