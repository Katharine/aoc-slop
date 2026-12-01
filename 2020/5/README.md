# 2020 Day 5: Binary Boarding

## Overview

Each boarding pass is a 10-character binary space partitioning string:
- The first 7 characters (`F`/`B`) select one of 128 rows (`0`–`127`).
- The last 3 characters (`L`/`R`) select one of 8 columns (`0`–`7`).
- The seat ID is `row * 8 + col`.

Because multiplying a 7-bit row by `8` (shifting left by 3 bits) and adding a 3-bit column simply concatenates their binary representations, the entire 10-character string directly encodes the seat ID in base 2 by mapping `F`/`L` → `0` and `B`/`R` → `1`.

## Part 1 (`part1.py`)

Translate each boarding pass via `str.maketrans("FBLR", "0101")`, parse it with `int(..., 2)`, and return the maximum seat ID.

- **Answer**: `894`

## Part 2 (`part2.py`)

Collect all decoded seat IDs into a set and scan `range(min(ids) + 1, max(ids))` for the unique missing ID `s` whose immediate neighbors `s - 1` and `s + 1` are both present.

- **Answer**: `579`
