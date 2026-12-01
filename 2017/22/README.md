# Advent of Code 2017 - Day 22: Sporifica Virus

## Problem Summary

A virus carrier moves across an infinite 2D grid of compute nodes, starting in the center of the given initial map facing up. On each burst, the carrier turns based on the current node's state, updates that node's state, and steps forward one cell. The goal is to count how many bursts cause a node to become infected.

## Part 1 (`part1.py`)

Nodes toggle between two states: **clean** (`.`) and **infected** (`#`).

- **Clean**: turn left, mark infected (increment infection counter), move forward.
- **Infected**: turn right, mark clean, move forward.

With only `10,000` bursts, storing infected coordinates in a Python `set` of `(row, col)` tuples is clean and fast.

- **Answer**: `5266`

## Part 2 (`part2.py`)

Nodes cycle through four states: **clean** (`0`) -> **weakened** (`1`) -> **infected** (`2`) -> **flagged** (`3`) -> **clean** (`0`).

- **Clean**: turn left, become weakened.
- **Weakened**: keep going straight, become infected (increment infection counter).
- **Infected**: turn right, become flagged.
- **Flagged**: reverse direction, become clean.

To simulate `10,000,000` bursts quickly in pure Python, the grid is represented as a flat `bytearray` (`2048 x 2048`) centered on the initial map, with a sentinel value (`4`) placed along the four edges to detect any out-of-bounds excursion without per-step bounds checks. Direction is tracked as an index `0..3` into a 4-tuple of 1D index offsets `(-size, 1, size, -1)`.

- **Answer**: `2511895`
