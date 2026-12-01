# Advent of Code 2016 - Day 12: Leonardo's Monorail

## Problem Summary

Execute a small assembly-like language ("assembunny") operating on four integer registers (`a`, `b`, `c`, `d`) with four instructions:

- `cpy x y`: copy integer or register `x` into register `y`
- `inc x`: increment register `x` by 1
- `dec x`: decrement register `x` by 1
- `jnz x y`: jump relative by `y` if `x != 0`

- **Part 1**: Start all registers at `0` and find the final value of register `a`.
- **Part 2**: Start with register `c = 1` (others `0`) and find the final value of register `a`.

## Solution Approach

Both `part1.py` and `part2.py` implement an assembunny interpreter with a peephole optimization that collapses simple addition loops of the form `inc X; dec Y; jnz Y -2` (or `dec Y; inc X; jnz Y -2`) into `X += Y; Y = 0` when `Y > 0` and `X != Y`.

The input program computes a Fibonacci number (specifically $F_{28}$ when `c = 0`, and $F_{35}$ when `c = 1`) and adds $16 \times 17 = 272$. With the peephole optimization, both parts execute instantaneously.

## Answers

- **Part 1**: `318083`
- **Part 2**: `9227737`
