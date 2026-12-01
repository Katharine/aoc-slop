# Advent of Code 2018 - Day 14: Chocolate Charts

## Overview

Two Elves maintain a scoreboard of recipe scores (`0`-`9`) starting with `[3, 7]`, initially positioned at indices `0` and `1`. Each round:

1. They sum the scores of their two current recipes and append each digit of the sum to the scoreboard (either two digits `1` and `s - 10` if `s >= 10`, or a single digit `s`).
2. Each Elf advances forward by `1 + current_score` positions, wrapping around the end of the scoreboard.

## Part 1 (`part1.py`)

Simulate the scoreboard using a `bytearray` until its length reaches `n + 10` (where `n` is the puzzle input `793031`), then format the 10 scores starting at index `n` as a string.

- **Answer**: `4910101614`

## Part 2 (`part2.py`)

Treat the puzzle input (`793031`) as a sequence of digits and find the number of recipes to the left of its first occurrence on the scoreboard (i.e., its 0-based starting index).

To keep the ~20-million-recipe simulation fast in Python:
- Store scores in a compact `bytearray`.
- Once `len(scores) >= 11`, replace modulo wraparound with a single branch (`if e >= length: e -= length`), since `1 + score <= 10 < length`.
- Search in growing chunks using C-level `bytearray.find(target, prev_len - len(target) + 1)` rather than checking on every step, which also naturally handles matches that end on the first of two digits appended in the same round.

- **Answer**: `20253137`
