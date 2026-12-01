# Advent of Code 2017 - Day 8: I Heard You Like Registers

## Problem Summary

We are given a list of conditional register instructions of the form:

```text
<reg> <inc|dec> <amount> if <cond_reg> <op> <cond_val>
```

All registers start at `0`, and `<op>` is one of `>`, `<`, `>=`, `<=`, `==`, or `!=`.

## Solution

### Part 1 ([part1.py](part1.py))

Maintain register values in a `defaultdict(int)` (so all registers default to `0`), parse each instruction, map comparison operators via Python's `operator` module, and apply `inc`/`dec` whenever the condition holds. After processing all instructions, return `max(regs.values())`.

- **Answer:** `6611`

### Part 2 ([part2.py](part2.py))

Extend Part 1 by tracking a running maximum `highest` (initialized to `0`) and updating it after every register modification. Return `highest` after all instructions finish.

- **Answer:** `6619`
