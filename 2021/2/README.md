# Advent of Code 2021 — Day 2: Dive!

## Problem Summary

We are given a sequence of submarine navigation commands (`forward X`, `down X`, `up X`), starting from horizontal position `0` and depth `0`.

## Part 1 (`part1.py`)

Each command directly updates horizontal position or depth:
- `forward X`: increases horizontal position by `X`
- `down X`: increases depth by `X`
- `up X`: decreases depth by `X`

After processing all commands in a single `O(N)` pass, the answer is `horizontal * depth` (`1962940`).

## Part 2 (`part2.py`)

A third state variable, `aim` (starting at `0`), changes how commands behave:
- `down X`: increases `aim` by `X`
- `up X`: decreases `aim` by `X`
- `forward X`: increases horizontal position by `X` and increases depth by `aim * X`

Simulating these rules in a single `O(N)` pass yields `horizontal * depth` (`1813664422`).
