# Advent of Code 2015 - Day 2: I Was Told There Would Be No Math

## Problem Summary

Each line of input gives the dimensions `l x w x h` (in feet) of a rectangular box present. Sorting the three dimensions as `a <= b <= c` makes both parts straightforward.

## Part 1 (`part1.py`)

Each present requires wrapping paper equal to its surface area plus the area of its smallest face:

- Surface area: `2*(a*b + b*c + c*a)`
- Slack (smallest face): `a*b`
- Total per box: `3*a*b + 2*b*c + 2*c*a`

Summing across all boxes yields **`1606483`** square feet.

## Part 2 (`part2.py`)

Each present requires ribbon equal to the smallest perimeter of any face plus a bow equal to the box's volume:

- Wrap (smallest face perimeter): `2*(a + b)`
- Bow (volume): `a*b*c`
- Total per box: `2*(a + b) + a*b*c`

Summing across all boxes yields **`3842356`** feet.

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2015/2/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2015/2/part2.py
```
