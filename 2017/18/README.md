# Advent of Code 2017 - Day 18: Duet

## Overview

Day 18 introduces a small register-based assembly language with single-letter registers (initialized to `0`) and seven instructions (`snd`, `set`, `add`, `mul`, `mod`, `rcv`, `jgz`). Operands can be either register names or integer literals.

## Part 1 (`part1.py`)

We execute the program sequentially using a single register map (`defaultdict(int)`) and a program counter `pc`:

- `snd X` records the value of `X` as `last_sound`.
- `set`, `add`, `mul`, and `mod` update the destination register with the evaluated second operand.
- `jgz X Y` adjusts `pc` by the value of `Y` whenever the value of `X` is strictly greater than `0`.
- `rcv X` returns `last_sound` the first time it executes with a non-zero value of `X`.

- **Answer**: `2951`

## Part 2 (`part2.py`)

In Part 2, two copies of the program run concurrently with separate register banks (register `p` initialized to `0` and `1` respectively) and two FIFO `deque` message queues connecting them:

- `snd X` appends the value of `X` to the other program's inbox queue and increments the sender's send counter.
- `rcv X` pops the next value from the program's own inbox queue into register `X`, or pauses execution at the current instruction if the inbox is empty.

We alternate running program `0` and program `1` until each blocks on an empty inbox or terminates (jumps out of bounds). Once neither program makes progress in a round (both terminated or deadlocked waiting on empty queues), we return the number of values sent by program `1`.

- **Answer**: `7366`
