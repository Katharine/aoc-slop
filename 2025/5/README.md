# Advent of Code 2025 - Day 5: Cafeteria

## Problem Summary

The input consists of two sections separated by a blank line:
1. A list of inclusive fresh ingredient ID ranges (`start-end`), which may overlap.
2. A list of available ingredient IDs.

- **Part 1**: Count how many of the available ingredient IDs fall into at least one fresh range.
- **Part 2**: Ignore the available IDs and count the total number of distinct ingredient IDs covered by the union of all fresh ranges.

## Approach

Both parts rely on merging overlapping (or adjacent) inclusive intervals:
1. Parse each `start-end` line into a `(start, end)` integer pair and sort by `start`.
2. Sweep through the sorted ranges, merging `(start, end)` into the previous interval `(prev_start, prev_end)` whenever `start <= prev_end + 1` by updating `prev_end = max(prev_end, end)`.

### Part 1 ([`part1.py`](part1.py))
- After merging the ranges into sorted, disjoint intervals, check each available ingredient ID with binary search (`bisect_right` on the interval start points) to see whether it lies within the candidate interval.
- Time complexity: $O(R \log R + Q \log R)$, where $R$ is the number of ranges and $Q$ is the number of available IDs.

### Part 2 ([`part2.py`](part2.py))
- Because the ranges contain large 64-bit-scale integer IDs, enumerating individual IDs is infeasible.
- Once merged into disjoint inclusive intervals `[start, end]`, the total number of distinct fresh ingredient IDs is simply $\sum (\text{end} - \text{start} + 1)$.
- Time complexity: $O(R \log R)$.

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2025/5/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2025/5/part2.py
```

## Answers

- **Part 1**: `558`
- **Part 2**: `344813017450467`
