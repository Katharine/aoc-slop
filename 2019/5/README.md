# 2019 Day 5: Sunny with a Chance of Asteroids

## Overview

Day 5 extends the Intcode computer from Day 2 to run the Thermal Environment Supervision Terminal (TEST) diagnostic program, adding I/O instructions, parameter modes, conditional jumps, and comparisons.

## Part 1

- **New instructions**:
  - Opcode `3` (input): reads one integer from the input stream and stores it at the address given by its single parameter (`ip += 2`).
  - Opcode `4` (output): emits the value of its single parameter (`ip += 2`).
- **Parameter modes**: Each instruction encodes the opcode in its rightmost two digits (`instr % 100`) and parameter modes right-to-left in the higher digits (`0` = position mode, `1` = immediate mode). Write destinations are always treated as positions.
- **Result**: Running the diagnostic program with input `1` produces all `0` test results followed by the final diagnostic code `6761139` ([part1.py](part1.py)).

## Part 2

- **Additional instructions**:
  - Opcode `5` (jump-if-true): sets `ip` to the second parameter if the first parameter is non-zero; otherwise `ip += 3`.
  - Opcode `6` (jump-if-false): sets `ip` to the second parameter if the first parameter is zero; otherwise `ip += 3`.
  - Opcode `7` (less than): stores `1` if the first parameter is less than the second, else `0`, at the address given by the third parameter (`ip += 4`).
  - Opcode `8` (equals): stores `1` if the first parameter equals the second, else `0`, at the address given by the third parameter (`ip += 4`).
- **Result**: Running the upgraded Intcode computer on the diagnostic program with input `5` outputs the single diagnostic code `9217546` ([part2.py](part2.py)).
