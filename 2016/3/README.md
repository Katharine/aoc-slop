# Advent of Code 2016 — Day 3: Squares With Three Sides

## Problem Summary

Each line of the input contains three whitespace-separated positive integers representing candidate side lengths of triangles. A triple `(a, b, c)` forms a valid triangle if and only if the triangle inequality holds strictly for every pair of sides:

- `a + b > c`
- `a + c > b`
- `b + c > a`

## Part 1 (`part1.py`)

Read each row as a candidate triangle `(a, b, c)` and count how many rows satisfy the triangle inequality.

- **Answer**: `1032`

## Part 2 (`part2.py`)

Instead of reading horizontally by row, read triples vertically in groups of three consecutive rows for each of the three columns (`(rows[i][col], rows[i + 1][col], rows[i + 2][col])`), and count how many of these vertical triangles are valid.

- **Answer**: `1838`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2016/3/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2016/3/part2.py
```
