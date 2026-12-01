# Advent of Code 2015 - Day 11: Corporate Policy

## Problem Summary

Santa generates new 8-letter lowercase passwords by incrementing the previous password like a base-26 counter (`a`–`z`, carrying right to left) until a password meets all three security requirements:

1. Contains an increasing straight of at least three consecutive letters (e.g. `abc`, `bcd`, ..., `xyz`).
2. Contains none of the confusing letters `i`, `o`, or `l`.
3. Contains at least two different, non-overlapping pairs of identical letters (e.g. `aa` and `bb`).

## Solution Approach

- **Skipping forbidden characters (`increment`)**: Whenever the string contains (or increments into) `i`, `o`, or `l`, that character is bumped to the next letter (`j`, `p`, `m`) and every character to its right is reset to `a`. This skips entire invalid subtrees in one step rather than stepping through them one by one.
- **Validation (`is_valid`)**:
  - `has_no_forbidden`: checks that none of `i`, `o`, `l` appear.
  - `has_straight`: scans all 3-character windows for consecutive ASCII code points (`b == a + 1` and `c == b + 1`).
  - `has_two_pairs`: greedily scans left to right, adding each matched pair's character to a set and advancing by 2 on a match so pairs cannot overlap, and checks that at least 2 distinct pair letters were found.
- **Part 1 (`part1.py`)**: Calls `next_password` once on the input (`hxbxwxba`) → `hxbxxyzz`.
- **Part 2 (`part2.py`)**: Calls `next_password` twice on the input (finding the next valid password after `hxbxxyzz`) → `hxcaabcc`.

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2015/11/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2015/11/part2.py
```
