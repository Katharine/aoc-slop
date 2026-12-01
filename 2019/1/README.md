# Advent of Code 2019 - Day 1: The Tyranny of the Rocket Equation

## Problem Summary

Given a list of spacecraft module masses, compute the total fuel needed to launch all modules.

## Part 1 (`part1.py`)

For each module of mass $m$, the fuel required is:

$$\lfloor m / 3 \rfloor - 2$$

`part1.py` parses each integer line from the puzzle input, computes `mass // 3 - 2`, and sums the results across all modules.

- **Answer:** `3269199`

## Part 2 (`part2.py`)

Fuel itself has mass and requires additional fuel using the same formula, applied iteratively until the incremental fuel requirement is zero or negative (treated as `0`).

`part2.py` calculates each module's total fuel independently by repeatedly computing `fuel = mass // 3 - 2` while `fuel > 0`, accumulating `fuel` and setting `mass = fuel`, then sums the totals across all modules.

- **Answer:** `4900909`
