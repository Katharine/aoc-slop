# 2021 Day 12: Passage Pathing

## Problem Summary

We are given an undirected graph of caves where uppercase names represent **big caves** (visitable any number of times) and lowercase names represent **small caves**, with designated `start` and `end` caves.

- **Part 1**: Count all distinct paths from `start` to `end` that visit each small cave at most once.
- **Part 2**: Count all distinct paths from `start` to `end` where at most one small cave (other than `start` and `end`) may be visited twice, and all other small caves are visited at most once.

## Solution Approach

Because the number of small caves is small and no two big caves are directly adjacent, we can count paths cleanly using top-down dynamic programming (memoized DFS with `functools.cache`):

- **Part 1 (`part1.py`)**: State is `(node, visited_mask)`, where `visited_mask` is a bitmask of small caves already visited along the current path. Reaching `end` returns `1`; moving to `start` or an already-visited small cave is skipped, while big caves leave `visited_mask` unchanged.
- **Part 2 (`part2.py`)**: State is `(node, visited_mask, used_twice)`, adding a boolean flag tracking whether any small cave has already been visited a second time. When encountering an already-visited small cave (other than `start`), we may still transition into it if `used_twice` is `False`, flipping `used_twice` to `True`.

## Answers

- **Part 1**: `4411`
- **Part 2**: `136767`
