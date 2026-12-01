# Advent of Code 2015 — Day 23: Opening the Turing Lock

## Problem Summary

We simulate a small two-register (`a` and `b`) machine with six instructions (`hlf`, `tpl`, `inc`, `jmp`, `jie`, `jio`) that halts when the instruction pointer steps outside the defined program.

## Solution

Both parts execute the same straightforward instruction interpreter (`parse` + `run`):

- **Part 1** ([part1.py](part1.py)): Initializes `a = 0, b = 0` and runs until termination, returning the final value in register `b`.
  - Under the hood, the puzzle program initializes `a` via a sequence of `tpl`/`inc` operations and then enters a loop that repeatedly replaces `a` with `a // 2` if even or `3 * a + 1` if odd, incrementing `b` each step until `a == 1` (computing the Collatz stopping time).
  - Answer: `170`

- **Part 2** ([part2.py](part2.py)): Runs the exact same interpreter with initial state `a = 1, b = 0`. The opening `jio a, +16` takes a different initialization branch before entering the same Collatz loop.
  - Answer: `247`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2015/23/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2015/23/part2.py
```
