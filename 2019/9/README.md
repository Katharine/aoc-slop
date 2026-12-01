# 2019 Day 9: Sensor Boost

## Overview

Day 9 completes the Intcode virtual machine by adding three features on top of the Day 5/7 specification:

1. **Relative parameter mode (mode `2`)**: Addresses are computed as `relative_base + parameter_value` for both reads and writes, with `relative_base` starting at `0`.
2. **Relative base offset instruction (opcode `9`)**: Adds its single parameter's value to `relative_base`.
3. **Extended memory and arbitrary-precision integers**: Memory beyond the initial program defaults to `0` (backed by Python's `collections.defaultdict(int)` with non-negative address checks), and Python's native arbitrary-precision `int` handles large numbers automatically.

## Part 1 (`part1.py`)

Implements the complete Intcode interpreter (`run_intcode`), verifies the three example programs (quine, 16-digit multiplication, and large-integer output), and runs the BOOST program with input `1` (test mode) to obtain the BOOST keycode (`4080871669`).

## Part 2 (`part2.py`)

Reuses `run_intcode` from `part1.py` and runs the BOOST program with input `2` (sensor boost mode) to compute the coordinates of the distress signal (`75202`).
