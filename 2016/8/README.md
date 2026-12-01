# Advent of Code 2016 — Day 8: Two-Factor Authentication

## Overview

We simulate a `50 × 6` monochrome pixel screen that starts completely off and processes a sequence of three operations:

1. `rect AxB`: turn on all pixels in the top-left `A × B` rectangle.
2. `rotate row y=A by B`: cyclically shift row `A` right by `B` pixels.
3. `rotate column x=A by B`: cyclically shift column `A` down by `B` pixels.

## Part 1 (`part1.py`)

We represent the display as a `6 × 50` boolean grid and apply each instruction in order using slice-based cyclic rotations (`row[-shift:] + row[:-shift]` for rows, and the equivalent on extracted column lists). After all instructions execute, we count the number of lit (`True`) pixels.

- **Answer:** `128`

## Part 2 (`part2.py`)

The final `50 × 6` screen encodes 10 capital letters, each in a `5 × 6` pixel cell. `part2.py` reuses the simulation from `part1.py`, renders the grid, splits it into ten `5 × 6` glyphs, and decodes each glyph via a lookup table for the Advent of Code `5 × 6` bitmap font:

```text
####..##...##..###...##..###..#..#.#...#.##...##..
#....#..#.#..#.#..#.#..#.#..#.#..#.#...##..#.#..#.
###..#..#.#..#.#..#.#....#..#.####..#.#.#..#.#..#.
#....#..#.####.###..#.##.###..#..#...#..####.#..#.
#....#..#.#..#.#.#..#..#.#....#..#...#..#..#.#..#.
####..##..#..#.#..#..###.#....#..#...#..#..#..##..
```

- **Answer:** `EOARGPHYAO`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2016/8/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2016/8/part2.py
```
