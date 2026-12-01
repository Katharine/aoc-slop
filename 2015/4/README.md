# 2015 Day 4: The Ideal Stocking Stuffer

## Problem Summary

Given a secret key (`yzbqklnj`), find the lowest positive integer `n` (`1, 2, 3, ...`) such that the hexadecimal MD5 hash of `<secret_key><n>` starts with a target number of leading zeroes:

- **Part 1**: At least five leading zeroes (`00000...`).
- **Part 2**: At least six leading zeroes (`000000...`).

## Solution

Since MD5 behaves like a cryptographic random oracle, there is no shortcut to invert the hash; we perform a linear search over positive integers starting from `1` using Python's `hashlib.md5`.

To avoid hex-encoding overhead on every iteration, we inspect the raw 16-byte binary `digest()` directly:

- **Part 1** (`part1.py`): Five leading hex zeroes correspond to the first two bytes being `0` and the upper nibble of the third byte being `0` (`digest[0] == 0 and digest[1] == 0 and digest[2] < 16`).
- **Part 2** (`part2.py`): Six leading hex zeroes correspond to the first three bytes all being `0` (`digest[0] == 0 and digest[1] == 0 and digest[2] == 0`).

Short-circuiting on `digest[0] == 0` eliminates 255/256 candidates on the first byte check, allowing Python to find both answers quickly.

## Answers

- **Part 1**: `282749`
- **Part 2**: `9962624`
