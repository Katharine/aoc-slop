# Advent of Code 2019 - Day 2: 1202 Program Alarm

## Overview

Day 2 introduces the **Intcode** computer: a memory array of integers executed sequentially starting from instruction pointer `0`. Each instruction consists of an opcode followed by positional parameters:

- Opcode `1`: Add the values stored at addresses `mem[ip + 1]` and `mem[ip + 2]`, and write the sum to address `mem[ip + 3]`. Advance `ip` by `4`.
- Opcode `2`: Multiply the values stored at addresses `mem[ip + 1]` and `mem[ip + 2]`, and write the product to address `mem[ip + 3]`. Advance `ip` by `4`.
- Opcode `99`: Halt execution immediately.

## Part 1 (`part1.py`)

Before executing the puzzle input program, restore the "1202 program alarm" state by setting `mem[1] = 12` and `mem[2] = 2`. Run the Intcode interpreter until opcode `99` is reached and read the final value at address `0`.

- **Answer**: `3706713`

## Part 2 (`part2.py`)

Search all pairs of inputs `noun` (`mem[1]`) and `verb` (`mem[2]`) in `0..99` (inclusive), resetting memory to a fresh copy of the initial program on each attempt, to find the pair that produces `19690720` at address `0`. Because there are only $100 \times 100 = 10{,}000$ candidates and each run executes in microseconds, an exhaustive search finishes almost instantaneously (`noun = 86`, `verb = 9`), yielding `100 * noun + verb`.

- **Answer**: `8609`
