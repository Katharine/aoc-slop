# Day 1: Dusty Shed

## Problem Summary

Given a list of integer container IDs (one per line):

- **Part 1**: Find the **three most common** IDs and multiply them together.
- **Part 2**: Find the **three least common** IDs and multiply them together.

## Solution

Both parts parse the non-empty lines into integers and count frequencies with `collections.Counter`:

- [part1.py](part1.py) takes the top three entries via `counts.most_common(3)` and multiplies them with `math.prod`.
- [part2.py](part2.py) takes the bottom three entries via `counts.most_common()[-3:]` and multiplies them with `math.prod`.

Time complexity is $O(N + K \log K)$ (or $O(N)$ to count plus sorting $K$ distinct IDs), where $N = 2012$ lines and $K = 500$ distinct IDs in the puzzle input.

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2026/1/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2026/1/part2.py
```
