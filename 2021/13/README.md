# Advent of Code 2021 - Day 13: Transparent Origami

## Problem Summary

We are given a set of `(x, y)` dot coordinates on a sheet of transparent paper and a sequence of fold instructions along horizontal (`y=v`) or vertical (`x=v`) lines. Folding reflects dots past the fold line onto the opposite side, merging overlapping dots.

## Approach

- **Coordinate representation**: Store active dots in a `set[tuple[int, int]]` so overlapping dots automatically deduplicate.
- **Folding transformation**:
  - For a vertical fold along `x = v`: any dot with `x > v` maps to `(2*v - x, y)`; dots with `x < v` stay unchanged.
  - For a horizontal fold along `y = v`: any dot with `y > v` maps to `(x, 2*v - y)`; dots with `y < v` stay unchanged.

### Part 1 (`part1.py`)

Apply only the first fold instruction and return the size of the resulting dot set (`len(dots)`).

- **Answer**: `647`

### Part 2 (`part2.py`)

Apply all fold instructions in sequence and render the final `(x, y)` coordinates onto a 2D ASCII grid (`#` for dots, `.` for empty spaces), revealing eight 4×6 capital letters:

```text
#..#.####...##.#..#...##.###...##....##
#..#.#.......#.#..#....#.#..#.#..#....#
####.###.....#.####....#.#..#.#.......#
#..#.#.......#.#..#....#.###..#.......#
#..#.#....#..#.#..#.#..#.#.#..#..#.#..#
#..#.####..##..#..#..##..#..#..##...##.
```

- **Answer**: `HEJHJRCJ`
