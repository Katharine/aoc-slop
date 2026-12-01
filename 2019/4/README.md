# Advent of Code 2019 - Day 4: Secure Container

## Problem Summary

Given an inclusive six-digit numeric range (`124075-580769`), count how many numbers in the range satisfy the password criteria.

## Part 1 (`part1.py`)

A password is valid if:
1. It is a six-digit number within the input range.
2. Going left to right, the digits never decrease (`a <= b` for all adjacent pairs).
3. At least two adjacent digits are identical (`a == b` for some adjacent pair).

We iterate over every integer in `[lo, hi]`, check adjacent digit pairs of its string representation, and count those that are non-decreasing with at least one matching adjacent pair.

- **Answer**: `2150`

## Part 2 (`part2.py`)

Adds the requirement that at least one pair of adjacent matching digits is **not** part of a larger group of matching digits (i.e., there exists a run of identical digits of length exactly 2).

Because the digits are non-decreasing, all occurrences of any given digit are contiguous. Checking that a run of length exactly 2 exists is therefore equivalent to checking `2 in Counter(s).values()` after verifying the digits never decrease.

- **Answer**: `1462`
