# 2020 Day 8: Handheld Halting

## Problem Overview

We are given a small assembly-like boot program with three instructions operating on a single accumulator (`acc`, initialized to `0`) and a program counter (`pc`, initialized to `0`):

- `acc X`: adds `X` to the accumulator and advances `pc` by `1`.
- `jmp X`: jumps relative to the current instruction (`pc += X`).
- `nop X`: does nothing and advances `pc` by `1`.

## Part 1 (`part1.py`)

The unmodified boot code enters an infinite loop. We simulate the instructions while tracking visited instruction indices in a `set`. As soon as `pc` is already in `visited`, we stop and return the current accumulator value (`1600`).

- **Time complexity**: $O(N)$ where $N$ is the number of instructions.

## Part 2 (`part2.py`)

Exactly one `jmp` was corrupted to a `nop` or vice versa, and fixing it makes the program terminate normally by reaching `pc == len(instructions)`. We iterate over every `jmp` and `nop` instruction, temporarily swap it, and run the simulator. When a run terminates with `pc == len(instructions)`, we return the final accumulator value (`1543`).

- **Time complexity**: $O(N^2)$ worst-case (with $N = 654$, runs in milliseconds).
