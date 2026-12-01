# Advent of Code 2015 - Day 25: Let It Snow

## Problem Summary

- **Part 1**: Codes are arranged on an infinite 1-indexed grid filled diagonally up and to the right, starting at `(1, 1)` with `20151125`. Each subsequent code is computed as `(prev * 252533) % 33554393`. Given a target `(row, column)` from the puzzle input (`row 3010, column 3019`), find the code at that position.
- **Part 2**: Collecting the 50th and final star of 2015 by powering the weather machine once all 49 prior stars have been earned.

## Solution

### Part 1 ([part1.py](part1.py))

1. **Diagonal index**: Cell `(row, col)` lies on diagonal `d = row + col - 1`. All diagonals `1` through `d - 1` together contain `(d - 1) * d // 2` cells, and within diagonal `d` the cells are filled upward and rightward from `(d, 1)` to `(1, d)`, so `(row, col)` is the `col`-th cell on its diagonal. Thus its 1-based sequence index is:
   $$n = \frac{(d - 1)d}{2} + \text{col}$$
2. **Closed-form code computation**: Since each step multiplies by $252533$ modulo $33554393$, the $n$-th code is computed directly in $O(\log n)$ time via modular exponentiation:
   $$\text{code}(n) = \left(20151125 \cdot 252533^{n-1}\right) \bmod 33554393$$

For `(row=3010, col=3019)`, this gives index `18168397` and code `8997277`.

### Part 2

Day 25 Part 2 has no additional computation; once Part 1 and all 48 stars from Days 1–24 are complete, submitting the final star claim (`done`) awards the 50th star and completes Advent of Code 2015.

## Verification

- Verified `code_index` and `code_at` against all 36 values in the $6 \times 6$ example grid from the problem description.
- Submitted Part 1 (`8997277`) and confirmed both gold stars (`50*`) are awarded on `adventofcode.com/2015/day/25`.
