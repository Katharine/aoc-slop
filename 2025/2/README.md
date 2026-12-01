# Advent of Code 2025 - Day 2: Gift Shop

## Problem Summary

We are given a single line of comma-separated inclusive integer ranges `lo-hi` representing product IDs (without leading zeroes), and must sum all "invalid" IDs appearing across those ranges.

## Part 1 (`part1.py`)

An ID is invalid if its decimal representation consists of a sequence of digits repeated **exactly twice** (e.g., `55`, `6464`, `123123`).

Any such number of even length $2k$ has the form:

$$n = x \cdot (10^k + 1), \quad 10^{k-1} \le x \le 10^k - 1$$

For each range `[lo, hi]` and each valid half-length $k$, we intersect the feasible $x$ interval with $[10^{k-1}, 10^k - 1]$:

$$x_{\min} = \max\left(10^{k-1},\, \left\lceil \frac{\text{lo}}{10^k + 1} \right\rceil\right), \quad x_{\max} = \min\left(10^k - 1,\, \left\lfloor \frac{\text{hi}}{10^k + 1} \right\rfloor\right)$$

and add the arithmetic series sum directly in $O(1)$ per $(k, \text{range})$.

- **Answer**: `31210613313`

## Part 2 (`part2.py`)

An ID is invalid if its decimal representation consists of some sequence of digits repeated **at least twice** (e.g., `123123123`, `1212121212`, `1111111`).

A number of total length $L \ge 2$ formed by repeating a $k$-digit block ($k \mid L$ and $1 \le k \le L/2$) has the form:

$$n = x \cdot \frac{10^L - 1}{10^k - 1}, \quad 10^{k-1} \le x \le 10^k - 1$$

Because some numbers can be decomposed in multiple ways (for instance, `222222` is `2` × 6, `22` × 3, and `222` × 2), we generate all matching candidates per range for every valid $(L, k)$ pair into a `set` to deduplicate before summing.

- **Answer**: `41823587546`
