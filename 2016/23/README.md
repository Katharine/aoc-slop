# Advent of Code 2016 — Day 23: Safe Cracking

## Problem Summary

Extend the Day 12 assembunny interpreter (`cpy`, `inc`, `dec`, `jnz`) with a self-modifying `tgl x` instruction that toggles the instruction at offset `x` from the current instruction pointer:

- One-argument instructions: `inc` becomes `dec`, and all others (`dec`, `tgl`) become `inc`.
- Two-argument instructions: `jnz` becomes `cpy`, and all others (`cpy`) become `jnz`.
- Out-of-bounds toggles are ignored, and invalid instructions produced by toggling (such as `cpy 1 2`) are skipped if executed.

## Solution

### Part 1 ([part1.py](part1.py))

Implements a direct assembunny interpreter supporting `tgl` and skipping invalid toggled instructions, initialized with `a = 7` (and `b = c = d = 0`).

- **Answer**: `11026`

### Part 2 ([part2.py](part2.py))

Running with `a = 12` computes $12! + 73 \times 82$ using repeated increment/decrement loops, which is too slow to execute naively one instruction at a time.

`part2.py` keeps the full general assembunny interpreter (including dynamic `tgl` handling) and adds runtime peephole optimizations that recognize and collapse:

1. **Multiplication loops** (6 instructions): `cpy X R1; inc R2; dec R1; jnz R1 -2; dec R3; jnz R3 -5` (with either order of `inc`/`dec`) into `R2 += val(X) * R3; R1 = 0; R3 = 0`.
2. **Addition loops** (3 instructions): `inc R2; dec R1; jnz R1 -2` into `R2 += R1; R1 = 0`.

Because the patterns are matched against the live program instructions at each step, toggled code continues to execute faithfully while completing instantaneously.

- **Answer**: `479007586`
