# Advent of Code 2017 — Day 2: Corruption Checksum

## Part 1

Parse each row of the spreadsheet into a list of integers, compute `max(row) - min(row)` for every row, and sum those differences.

- **Implementation**: `part1.py`
- **Answer**: `48357`

## Part 2

Sort each row in descending order and inspect all pairs `(a, b)` with `a` appearing before `b` to find the unique pair where `a % b == 0`. Sum the integer quotients `a // b` across all rows.

- **Implementation**: `part2.py`
- **Answer**: `351`
