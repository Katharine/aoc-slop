# Advent of Code 2024 - Day 7: Bridge Repair

## Overview

Each line of input specifies a target test value and a sequence of positive integers. Operators are inserted between consecutive integers and evaluated strictly left-to-right (ignoring standard operator precedence). The goal is to sum the target values of all equations that can be satisfied.

## Part 1 (`part1.py`)

Only `+` and `*` are allowed.

Rather than branching forward through all $2^{n-1}$ operator combinations, we recurse **backward** from the rightmost operand `x = nums[idx]` against the current remaining `target`:
- **Base case (`idx == 0`)**: True iff `target == nums[0]`.
- **Undo `*`**: Valid only if `target % x == 0`, recursing on `target // x`.
- **Undo `+`**: Valid if `target >= x`, recursing on `target - x`.

Checking divisibility in reverse prunes almost all invalid branches immediately.

**Answer:** `4998764814652`

## Part 2 (`part2.py`)

Adds a third left-to-right concatenation operator `||` (e.g., `12 || 345 = 12345`).

We extend the same backward recursion with a precomputed power of ten `p = 10 ** len(str(x))` for each operand `x`:
- **Undo `*`**: `target % x == 0` → recurse on `target // x`.
- **Undo `||`**: `target % p == x` and `target > x` (ensuring a positive left prefix) → recurse on `target // p`.
- **Undo `+`**: `target > x` → recurse on `target - x`.

Backward pruning on both divisibility and trailing-digit matching keeps the search instantaneous across all 850 equations.

**Answer:** `37598910447546`
