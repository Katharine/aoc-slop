# Advent of Code 2022 — Day 4: Camp Cleanup

## Problem Summary

Each line of input describes a pair of inclusive integer ranges `a-b,c-d` representing section IDs assigned to two Elves.

## Part 1 (`part1.py`)

Count the number of pairs where one range **fully contains** the other.

Given two closed intervals $[a, b]$ and $[c, d]$ (with $a \le b$ and $c \le d$), one fully contains the other if and only if:

$$(a \le c \land d \le b) \lor (c \le a \land b \le d)$$

- **Answer**: `547`

## Part 2 (`part2.py`)

Count the number of pairs where the two ranges **overlap at all**.

Two closed intervals $[a, b]$ and $[c, d]$ intersect if and only if neither ends strictly before the other begins:

$$a \le d \land c \le b$$

- **Answer**: `843`

## Complexity

Both parts parse each line once and perform constant-time comparisons: $O(N)$ time and $O(1)$ auxiliary space, where $N$ is the number of assignment pairs.
