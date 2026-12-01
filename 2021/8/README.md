# Advent of Code 2021 Day 8: Seven Segment Search

## Overview

Each input line describes a malfunctioning four-digit seven-segment display: ten unique signal patterns (representing the digits `0`–`9` under an unknown permutation of signal wires `a`–`g`), followed by `|`, followed by a four-digit output value.

## Part 1 (`part1.py`)

Digits `1`, `4`, `7`, and `8` each use a unique number of segments (`2`, `4`, `3`, and `7`, respectively). Counting how many tokens in the output section of every line have a length in `{2, 3, 4, 7}` yields the answer: **512**.

## Part 2 (`part2.py`)

For each display, all ten digit patterns can be uniquely identified using set inclusion relationships on their wire sets:

1. **Unique lengths**:
   - `1`: length 2
   - `7`: length 3
   - `4`: length 4
   - `8`: length 7
2. **Length 6 (`0`, `6`, `9`)**:
   - `9` is the only 6-segment pattern that is a superset of `4`.
   - `0` is the remaining 6-segment pattern that is a superset of `1`.
   - `6` is the last remaining 6-segment pattern.
3. **Length 5 (`2`, `3`, `5`)**:
   - `3` is the only 5-segment pattern that is a superset of `1`.
   - `5` is the remaining 5-segment pattern that is a subset of `6`.
   - `2` is the last remaining 5-segment pattern.

Each output pattern is mapped back to its digit to form a four-digit integer, and summing across all 200 displays yields **1091165**.
