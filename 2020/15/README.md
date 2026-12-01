# Advent of Code 2020 — Day 15: Rambunctious Recitation

## Problem Summary

Starting from a list of initial numbers, players take turns speaking numbers based on the most recently spoken number:
- If that number had never been spoken before the previous turn, speak `0`.
- Otherwise, speak the difference between the previous turn and the most recent earlier turn on which that number was spoken.

- **Part 1**: Find the `2020`th number spoken.
- **Part 2**: Find the `30,000,000`th number spoken.

## Solution

Both parts simulate the sequence in $O(N)$ time and $O(N)$ space by storing only the most recent prior turn for each spoken number (updating the table for `last` right before advancing to the next turn):

- **`part1.py`**: Uses a Python `dict` mapping each previously spoken number to its most recent turn index (1-based) to compute the `2020`th spoken number (`1428`).
- **`part2.py`**: Because every generated age is strictly less than the target turn count (`30,000,000`), all spoken values are bounded by `max(target, max(starting) + 1)`. Replacing the hash map with a flat pre-allocated list (`last_seen = [0] * size`, using `0` as the sentinel for unseen numbers) avoids hashing overhead and computes the `30,000,000`th number (`3718541`) in a few seconds.

## Answers

- **Part 1**: `1428`
- **Part 2**: `3718541`
