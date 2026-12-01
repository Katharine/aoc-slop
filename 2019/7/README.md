# Advent of Code 2019 - Day 7: Amplification Circuit

## Overview

We run five copies of an Intcode computer ("amplifiers" A–E), each executing the same Amplifier Controller Software program with its own isolated memory and taking a unique phase setting as its first input.

## Part 1 (`part1.py`)

- The five amplifiers are chained in series (`A -> B -> C -> D -> E`), starting with input signal `0` to amplifier `A`.
- Phase settings are permutations of `{0, 1, 2, 3, 4}` (120 permutations total).
- For each permutation, we execute each amplifier's Intcode VM (supporting opcodes `1`–`8` and `99`, with position and immediate parameter modes) sequentially, passing `[phase, signal]` as inputs and forwarding the resulting output to the next amplifier.
- Answer: **`880726`**

## Part 2 (`part2.py`)

- The five amplifiers are wired in a feedback loop (`A -> B -> C -> D -> E -> A`) using permutations of `{5, 6, 7, 8, 9}`.
- Each amplifier runs as a stateful, pausable `IntcodeVM` instance that preserves its memory and instruction pointer, pausing on opcode `3` (input) whenever its input queue is empty and resuming once upstream outputs arrive.
- Amplifier `A` initially receives `[phase_A, 0]`, while `B`–`E` each start with `[phase_i]`. We step the amplifiers in round-robin fashion, forwarding every emitted output to the next amplifier's input queue and tracking the most recent output from amplifier `E` until all amplifiers halt.
- Answer: **`4931744`**
