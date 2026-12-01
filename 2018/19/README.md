# 2018 Day 19: Go With The Flow

## Overview

The puzzle extends the 16-opcode virtual machine from Day 16 with 6 registers (`r0`–`r5`) and an instruction pointer (`ip`) bound to a register declared by `#ip N`. Before each instruction executes, `ip` is written into `regs[N]`; after execution, `ip` is read back from `regs[N]` and incremented by 1. The program halts when `ip` leaves the valid instruction range.

## Part 1 (`part1.py`)

Part 1 asks for the value left in register `0` when the program halts starting from `[0, 0, 0, 0, 0, 0]`.

We implement the full 16-opcode VM with `#ip` binding and directly simulate the program. On our input, the initialization routine sets the target register (`r4`) to `861`, and the nested loop executes $861^2 \approx 7.4 \times 10^5$ iterations, halting quickly with `r0 = 1344`.

## Part 2 (`part2.py`)

Part 2 runs the same program starting with `r0 = 1`.

Disassembling the input shows two phases:

1. **Initialization (`ip = 0`, `17..35`)**:
   - Computes an initial target number `N` in `r4` (`861` for Part 1).
   - At `ip = 25` (`addr 1 0 1`), if `r0 == 0` it jumps straight to `ip = 1`. If `r0 == 1`, it adds a much larger constant (`10550400`) to `r4` (yielding `N = 10551261`), resets `r0 = 0`, and jumps to `ip = 1`.
2. **Main Loop (`ip = 1..16`)**:
   ```python
   for r5 in range(1, r4 + 1):
       for r2 in range(1, r4 + 1):
           if r5 * r2 == r4:
               r0 += r5
   ```
   This is an $O(N^2)$ loop computing the **sum of all positive divisors** of `r4` (`N`).

For `N = 10551261`, direct simulation would take ~$10^{14}$ iterations. Instead, `part2.py` simulates only the initialization phase until `ip == 1`, reads the target value `N` from the register compared in `eqrr`, and computes the sum of divisors of `N` in $O(\sqrt{N})$ time, yielding `16078144`.

## Answers

- **Part 1**: `1344`
- **Part 2**: `16078144`
