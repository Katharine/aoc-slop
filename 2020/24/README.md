# Advent of Code 2020 — Day 24: Lobby Layout

## Overview

A hexagonal grid of two-sided tiles (white/black, starting white) is modified by following step sequences from a reference tile, and then evolved according to hexagonal cellular automaton rules.

## Coordinate System

We represent the hex grid with axial coordinates `(q, r)`:

| Direction | `(dq, dr)` |
| --- | --- |
| `e` | `(+1, 0)` |
| `w` | `(-1, 0)` |
| `ne` | `(+1, -1)` |
| `sw` | `(-1, +1)` |
| `nw` | `(0, -1)` |
| `se` | `(0, +1)` |

## Part 1 (`part1.py`)

- Parse each line left-to-right into 1-character (`e`, `w`) or 2-character (`ne`, `nw`, `se`, `sw`) steps, summing their `(dq, dr)` vectors starting from `(0, 0)`.
- Track the set of black tiles by toggling (symmetric difference) each resulting coordinate in a `set`.
- The answer is the final cardinality of the black-tile set: **394**.

## Part 2 (`part2.py`)

Starting from the Part 1 black-tile set, simulate 100 simultaneous daily updates:

- Count how many black neighbors every adjacent coordinate has by incrementing a `Counter` for each of the 6 neighbors of every currently black tile.
- A tile is black on the next day if and only if:
  - it has **exactly 2** black neighbors (covers both white tiles flipping to black and black tiles staying black), or
  - it is currently black and has **exactly 1** black neighbor.
- Any black tile with 0 or more than 2 black neighbors flips back to white.
- After 100 days, the number of black tiles is **4036**.
