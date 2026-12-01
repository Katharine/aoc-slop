# Advent of Code 2017 - Day 15: Dueling Generators

## Overview

Two linear congruential generators (Park-Miller / Lehmer PRNGs) produce sequences of integers using modulus `2147483647` ($2^{31} - 1$):

- **Generator A**: $a_{n+1} = (a_n \times 16807) \bmod 2147483647$
- **Generator B**: $b_{n+1} = (b_n \times 48271) \bmod 2147483647$

A judge compares each pair of values and counts how many match in their lowest 16 bits (`(a & 0xFFFF) == (b & 0xFFFF)`).

## Part 1 (`part1.py`)

Directly iterate both generators 40,000,000 times, comparing the lowest 16 bits via a bitmask (`0xFFFF`) at each step and counting matches.

- **Answer**: `612`

## Part 2 (`part2.py`)

Each generator now filters its output independently before handing values to the judge:

- Generator A advances until `a % 4 == 0` (`(a & 3) == 0`).
- Generator B advances until `b % 8 == 0` (`(b & 7) == 0`).

We compare 5,000,000 filtered pairs using the same lowest-16-bit equality check.

- **Answer**: `285`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2017/15/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2017/15/part2.py
```
