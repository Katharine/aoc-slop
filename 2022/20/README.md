# 2022 Day 20: Grove Positioning System

## Problem Summary

We are given a circular list of `n` integers representing an encrypted coordinate file. To **mix** the file, each number is moved forward (if positive) or backward (if negative) by its value, wrapping around the circular list, strictly in the order the numbers originally appeared.

After mixing, the grove coordinates are the 1000th, 2000th, and 3000th numbers after `0` (wrapping around modulo `n`), and the answer is their sum.

## Approach

### Key Observations

1. **Duplicate values**: The input contains duplicate integers, so each entry is tagged with its original index `(orig_idx, val)` to uniquely identify it when locating its current position during mixing.
2. **Modular arithmetic on a circular list**: Removing the element being moved leaves `n - 1` remaining elements. Moving the element `val` steps around the circle wraps modulo `n - 1` (since moving `n - 1` positions returns it to the exact same cyclic gap). Thus, removing an item at `cur_idx` and inserting it at `(cur_idx + val) % (n - 1)` handles both positive and negative shifts cleanly in Python (where `%` always yields a non-negative remainder in `[0, n - 2]`).

### Part 1 (`part1.py`)

- Tag all numbers with their original indices and perform 1 round of mixing over the original order.
- Locate `0` in the mixed list and sum the values at offsets `1000`, `2000`, and `3000` modulo `n`.
- **Answer**: `7584`

### Part 2 (`part2.py`)

- Multiply every input number by the decryption key `811589153`.
- Run 10 rounds of mixing, iterating in the same original pre-mixed order on every round. Because shifts are reduced modulo `n - 1`, multiplying by the large key adds no extra runtime cost.
- Locate `0` and sum the 1000th, 2000th, and 3000th values after it.
- **Answer**: `4907679608191`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2022/20/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2022/20/part2.py
```
