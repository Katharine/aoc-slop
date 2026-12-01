# 2018 Day 21: Chronal Conversion

## Problem Analysis

The puzzle input is an assembly program for the 6-register VM introduced in Days 16 and 19, with the instruction pointer bound to register `4` (`#ip 4`).

Disassembling the program reveals three sections:

1. **Sanity check (instructions 0–4)**: Verifies `123 & 456 == 72`; if not, loops forever.
2. **Hash / PRNG loop (instructions 5–27)**: Starting from `r5 = 0`, repeatedly computes a new 24-bit value of `r5`:
   ```python
   r1 = r5 | 65536
   r5 = 4591209
   while True:
       r5 = (((r5 + (r1 & 255)) & 0xFFFFFF) * 65899) & 0xFFFFFF
       if r1 < 256:
           break
       r1 //= 256  # implemented via a slow loop in instructions 17-26
   ```
3. **Halt condition (instructions 28–30)**: Instruction 28 (`eqrr 5 0 3`) is the **only** instruction in the entire program that reads register `0`. If `r5 == r0`, instruction 29 jumps past the end of the program and halts; otherwise, instruction 30 jumps back to instruction 6.

## Part 1

To halt after executing the fewest instructions, register `0` must equal the very first value of `r5` that reaches instruction 28. `part1.py` runs the VM directly and returns `regs[5]` the first time `ip == 28`.

- **Answer:** `12446070`

## Part 2

Across iterations of the outer loop, the only persistent state entering instruction 6 is the 24-bit integer `r5`. Because `r5` takes values in a finite domain (`0 <= r5 < 2^24`), the sequence of values reaching instruction 28 is deterministic and must eventually enter a cycle.

Each distinct value `v` causes the program to halt on its *first* appearance, and each subsequent iteration executes strictly more instructions. Once a value repeats, no new values can ever be generated. Therefore, the value of `r0` that causes the program to halt after the most instructions is the **last unique value of `r5`** produced before the first repeated value.

`part2.py` extracts the program constants, simulates the decompiled loop (replacing the slow `r1 // 256` division loop with direct integer division), tracks seen `r5` values in a set, and returns the last value before a duplicate is encountered.

- **Answer:** `13928239`
