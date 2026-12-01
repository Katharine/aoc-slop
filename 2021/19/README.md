# Advent of Code 2021 - Day 19: Beacon Scanner

## Overview

Each scanner detects beacons within a 3D cube centered on itself, reporting their relative `(x, y, z)` coordinates under an unknown translation and one of 24 proper 3D cube rotations (signed axis permutations with determinant `+1`). Overlapping pairs of scanners share at least 12 beacons.

## Solution

### Scanner Alignment (`part1.py`, `part2.py`)

1. **Proper 3D Rotations**: Enumerate all `3! * 2^3 = 48` signed permutation matrices and filter to the 24 with determinant `+1`.
2. **Rotation-Invariant Pair Signatures**: For each scanner, compute a multiset of pairwise signatures `tuple(sorted((|dx|, |dy|, |dz|)))` across all beacon pairs. Because 12 common beacons yield at least $\binom{12}{2} = 66$ matching pairs, candidate overlaps are filtered quickly before trying explicit rotations.
3. **BFS Reconstruction**: Anchor scanner `0` at `(0, 0, 0)` with identity orientation. Repeatedly align remaining scanners against newly aligned scanners: for each of the 24 rotations, count translation offsets `a - R(b)` across all pairs of points `(a, b)`; an offset with count $\ge 12$ uniquely determines the scanner's position and transforms its beacons into scanner `0`'s coordinate frame.

### Part 1 (`part1.py`)

Collect the union of all transformed beacon coordinates across all aligned scanners and count the unique points.

- **Answer**: `330`

### Part 2 (`part2.py`)

Compute the maximum Manhattan distance $|x_1 - x_2| + |y_1 - y_2| + |z_1 - z_2|$ over all pairs of reconstructed scanner positions.

- **Answer**: `9634`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2021/19/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2021/19/part2.py
```
