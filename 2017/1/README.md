# 2017 Day 1: Inverse Captcha

## Problem Summary

Given a circular sequence of digits of length $n$:

- **Part 1**: Sum all digits that match the immediately following digit in the circular list (offset $1$).
- **Part 2**: Sum all digits that match the digit halfway around the circular list (offset $n / 2$, where $n$ is guaranteed to be even).

## Solution

Both parts scan the stripped digit string `s` of length $n$ in $O(n)$ time and $O(1)$ extra space, comparing `s[i]` with `s[(i + step) % n]` and summing `int(s[i])` whenever they match:

- [`part1.py`](part1.py): uses `step = 1`. Answer: `1158`.
- [`part2.py`](part2.py): uses `step = len(s) // 2`. Answer: `1132`.
