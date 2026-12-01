# 2015 Day 15: Science for Hungry People

## Overview

Given a list of cookie ingredients—each with per-teaspoon `capacity`, `durability`, `flavor`, `texture`, and `calories`—we must choose non-negative integer teaspoon amounts summing to `100` to maximize the cookie's total score.

A cookie's score is the product of the four non-calorie property totals, where any negative property total is clamped to `0`.

## Approach

With $N = 4$ ingredients and a budget of $100$ teaspoons, the total number of weak compositions is:

$$\binom{100 + 4 - 1}{4 - 1} = \binom{103}{3} = 176{,}851$$

Because this search space is small, an exhaustive enumeration over all valid allocations via a recursive generator (`compositions(n, total)`) runs quickly and generalizes cleanly to any number of ingredients.

- **Part 1 (`part1.py`)**: Parses the five integer properties per ingredient using a regex, iterates over every composition of `100` into `len(ingredients)` parts, computes each of the first four property sums (short-circuiting to `0` if any sum is $\le 0$), and tracks the maximum product.
  - Answer: `21367368`
- **Part 2 (`part2.py`)**: Adds a calorie constraint before scoring—skipping any allocation whose calorie total (`sum(a * ing[4] ...)`) does not equal `500`—and tracks the maximum score among valid 500-calorie recipes.
  - Answer: `1766400`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2015/15/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2015/15/part2.py
```
