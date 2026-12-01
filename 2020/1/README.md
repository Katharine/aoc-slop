# 2020 Day 1: Report Repair

## Overview

Given a list of integer expense entries, find entries that sum to `2020` and return their product.

## Part 1 (`part1.py`)

We need two entries `a` and `b` such that `a + b = 2020`.

- Iterate through the parsed integers while maintaining a `seen` hash set of previously visited values.
- For each entry `x`, check if `2020 - x` is already in `seen`. If so, return `x * (2020 - x)`.
- Checking before inserting guarantees the two entries come from distinct positions in the list (even if `1010` appeared once).
- **Complexity**: `O(n)` time, `O(n)` space.
- **Answer**: `972576`

## Part 2 (`part2.py`)

We need three entries `a`, `b`, and `c` such that `a + b + c = 2020`.

- Fix the first entry `nums[i]` and reduce the remaining problem to 2-sum with target `2020 - nums[i]` over the suffix `nums[i + 1:]`.
- Using a hash set `seen` per outer iteration finds the matching pair in linear time while ensuring all three indices are distinct.
- **Complexity**: `O(n^2)` time, `O(n)` space.
- **Answer**: `199300880`
