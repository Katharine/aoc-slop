# Advent of Code 2017 - Day 6: Memory Reallocation

## Problem Summary

Given an array of memory banks containing block counts, repeatedly perform redistribution cycles:
1. Choose the bank with the highest block count (breaking ties by lowest index).
2. Remove all blocks from that bank.
3. Redistribute them one by one starting at the next bank, wrapping around the end of the array.

## Part 1

Track every seen configuration as an immutable tuple in a hash set (`seen`), initialized with the starting state. On each cycle, compute `q, r = divmod(blocks, n)` to add `q` blocks to every bank and `1` extra block to the `r` banks immediately following the selected bank (modulo `n`). Stop as soon as a newly produced configuration is already in `seen` and return the cycle count.

- **Answer**: `6681`

## Part 2

Replace the `seen` set with a dictionary mapping each configuration tuple to the cycle number when it was first observed (starting with `{initial_state: 0}`). When a repeated state is encountered at cycle `cycles`, the length of the infinite loop is `cycles - seen[state]`.

- **Answer**: `2392`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2017/6/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2017/6/part2.py
```
