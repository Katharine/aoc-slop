# Advent of Code 2021 — Day 24: Arithmetic Logic Unit

## Problem Summary

We are given a 252-instruction MONAD program for a 4-register (`w`, `x`, `y`, `z`) Arithmetic Logic Unit (ALU) that validates 14-digit model numbers (digits `1`–`9`, no `0`s). A model number is valid iff `z == 0` when the program finishes.

- **Part 1**: Find the **largest** valid 14-digit model number.
- **Part 2**: Find the **smallest** valid 14-digit model number.

## Solution Approach

Inspecting MONAD reveals it consists of **14 identical 18-instruction blocks**, one per input digit `w`, parameterized only by three constants `(div_z, add_x, add_y)`:

```python
x = (z % 26) + add_x
z //= div_z  # div_z is either 1 or 26
if x != w:
    z = z * 26 + w + add_y
```

Because `z` starts at `0` and every `w + add_y` satisfies `1 <= w + add_y < 26`, `z` behaves as a **base-26 stack**:

- **7 push blocks** (`div_z == 1`): Always have `add_x >= 10`, so `(z % 26) + add_x != w` is guaranteed for any digit `w in 1..9`. Each pushes `w_j + add_y_j` onto the base-26 stack.
- **7 pop blocks** (`div_z == 26`): Pop the top base-26 digit `w_j + add_y_j` via `div z 26`. To avoid pushing a replacement digit back onto `z`, the condition `(w_j + add_y_j) + add_x_i == w_i` must hold.

Since there are 7 mandatory pushes and only 7 pop opportunities, `z == 0` at the end if and only if **every** pop block satisfies its paired constraint:

```
w_i = w_j + (add_y_j + add_x_i)
```

Matching pushes and pops with a stack extracts 7 independent linear constraints between disjoint pairs of digits `(j, i)`. For each pair with `delta = add_y_j + add_x_i`:

- **Part 1 (`part1.py`)** maximizes both digits in `1..9`: if `delta >= 0`, set `w_i = 9, w_j = 9 - delta`; otherwise set `w_j = 9, w_i = 9 + delta`.
- **Part 2 (`part2.py`)** minimizes both digits in `1..9`: if `delta >= 0`, set `w_j = 1, w_i = 1 + delta`; otherwise set `w_i = 1, w_j = 1 - delta`.

Both solvers also implement a full ALU interpreter (`run_alu`), tested against the puzzle examples, to verify that the resulting model number leaves `z == 0` when executed on the raw MONAD program.

## Results

- **Part 1**: `99799212949967`
- **Part 2**: `34198111816311`
