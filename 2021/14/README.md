# Advent of Code 2021 — Day 14: Extended Polymerization

## Problem Summary

Given an initial polymer template string and a set of pair insertion rules of the form `AB -> C`, each step simultaneously inserts element `C` between every adjacent pair `AB` in the polymer. The goal is to find the difference between the counts of the most common and least common elements after a given number of steps:

- **Part 1**: 10 steps (`2703`)
- **Part 2**: 40 steps (`2984946368465`)

## Approach

Since the polymer length nearly doubles at every step ($O(2^N)$), explicitly constructing the string becomes infeasible for 40 steps. Instead, notice that the order of pairs does not affect future insertions—only the frequency of each adjacent pair matters.

1. Initialize `pair_counts` with the counts of all adjacent 2-character pairs in the starting template, and `elem_counts` with the character counts of the template.
2. On each step, for every pair `AB` with count $k$:
   - If a rule `AB -> C` exists, `AB` splits into $k$ copies of `AC` and $k$ copies of `CB` in the next step, and $k$ new occurrences of `C` are added to `elem_counts`.
   - Otherwise, `AB` carries forward unchanged with count $k$.
3. After the required number of steps (10 for Part 1, 40 for Part 2), return `max(elem_counts.values()) - min(elem_counts.values())`.

This runs in $O(\text{steps} \times |\text{rules}|)$ time and $O(|\text{rules}|)$ space, solving both Part 1 and Part 2 almost instantaneously.

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2021/14/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2021/14/part2.py
```
