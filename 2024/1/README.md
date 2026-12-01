# 2024 Day 1: Historian Hysteria

## Problem Summary

The input consists of two columns of integer location IDs (left list and right list).

## Part 1 (`part1.py`)

Pair up the smallest numbers from each list, the second-smallest from each list, and so on, then sum the absolute differences between every pair.

- **Approach**: Parse the input into `left` and `right` lists, sort both lists in ascending order, and sum `abs(a - b)` across `zip(left, right)`.
- **Complexity**: $O(N \log N)$ time due to sorting, $O(N)$ space.
- **Answer**: `2904518`

## Part 2 (`part2.py`)

Compute a similarity score by multiplying each number in the left list by the number of times it appears in the right list and summing all products.

- **Approach**: Build a frequency map (`collections.Counter`) of the right list, then sum `a * right_counts[a]` for every `a` in the left list.
- **Complexity**: $O(N)$ time and $O(N)$ space.
- **Answer**: `18650129`
