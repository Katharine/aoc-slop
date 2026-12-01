# Advent of Code 2018 - Day 16: Chronal Classification

## Problem Summary

We are given a 4-register CPU (`r[0..3]`, initially all `0`) with 16 opcodes (`addr`, `addi`, `mulr`, `muli`, `banr`, `bani`, `borr`, `bori`, `setr`, `seti`, `gtir`, `gtri`, `gtrr`, `eqir`, `eqri`, `eqrr`), whose numeric IDs `0..15` are unknown. The input consists of:
1. A list of execution samples (`Before`, instruction `op A B C`, `After`).
2. A test program of numeric instructions.

## Part 1 (`part1.py`)

Implement all 16 opcode behaviors and, for each sample, evaluate every opcode against the `Before` registers and instruction arguments `(A, B, C)` to count how many opcodes produce the exact `After` register state. Count the samples matching 3 or more opcodes.

- **Answer:** `517`

## Part 2 (`part2.py`)

1. For each numeric opcode `0..15`, intersect the set of matching opcode names across all samples with that opcode number.
2. Repeatedly eliminate uniquely determined opcodes (constraint propagation) until all 16 opcode numbers map bijectively to the 16 opcode names, and verify that the mapping satisfies all samples.
3. Execute the test program starting from registers `[0, 0, 0, 0]` using the deduced opcode mapping and read register `0`.

- **Answer:** `667`
