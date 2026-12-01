# 2022 Day 6: Tuning Trouble

## Problem Summary

Given a continuous datastream buffer of characters, find the 1-indexed end position of the first contiguous window of distinct characters:

- **Part 1 (`part1.py`)**: Start-of-packet marker — first window of **4** distinct characters.
- **Part 2 (`part2.py`)**: Start-of-message marker — first window of **14** distinct characters.

## Approach

Slide a fixed-size window of length `k` (`k = 4` for Part 1, `k = 14` for Part 2) across the datastream string `s`, checking for the smallest `i` in `range(k, len(s) + 1)` such that `len(set(s[i - k : i])) == k`. Since the input has length ~4,095 and `k <= 14`, this $O(n \cdot k)$ scan runs instantaneously.

## Answers

- **Part 1**: `1848`
- **Part 2**: `2308`
