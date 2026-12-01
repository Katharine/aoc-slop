# Advent of Code 2017 - Day 23: Coprocessor Conflagration

## Problem Summary

We are given a 32-instruction assembly program for an experimental coprocessor with eight registers (`a`–`h`, initialized to `0`) and four instructions: `set`, `sub`, `mul`, and `jnz`.

## Part 1

With `a = 0` (debug mode), we simulate the VM directly and count how many times the `mul` instruction is executed.

In debug mode, the program skips the large initialization block, sets `b = c = 84`, and runs a nested loop over `d in 2..83` and `e in 2..83`, invoking `mul g e` once per iteration for `(84 - 2)² = 6724` multiplications.

- **Solution**: [`part1.py`](part1.py)
- **Answer**: `6724`

## Part 2

Setting `a = 1` disables debug mode and executes the initialization block:

- `b = 84 * 100 + 100000 = 108400`
- `c = b + 17000 = 125400`

Disassembling the loop structure (instructions 8–31) shows what the program computes:

```python
h = 0
for b in range(108400, 125400 + 1, 17):
    f = 1
    for d in range(2, b):
        for e in range(2, b):
            if d * e == b:
                f = 0
    if f == 0:
        h += 1
```

The nested `d`/`e` loops check whether there exist integers `2 <= d < b` and `2 <= e < b` with `d * e == b` — i.e., whether `b` is composite. Register `h` therefore counts the composite numbers in the arithmetic progression `108400, 108417, ..., 125400` (inclusive).

Rather than running the $O(b^2)$ trial loop, `part2.py` executes the initialization prefix to extract `b`, `c`, and the step (`17`), and checks compositeness via $O(\sqrt{b})$ trial division.

- **Solution**: [`part2.py`](part2.py)
- **Answer**: `903`
