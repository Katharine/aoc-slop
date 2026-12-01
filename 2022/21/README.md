# Advent of Code 2022 - Day 21: Monkey Math

## Overview

Each line defines a monkey that either yells a constant integer or waits for two other monkeys and yells the result of a binary arithmetic operation (`+`, `-`, `*`, `/`).

## Part 1

- **File**: `part1.py`
- **Approach**: Parse each monkey's job into a dictionary and evaluate `root` recursively with memoization (`functools.lru_cache`). Arithmetic is performed using exact `fractions.Fraction` values to avoid any floating-point precision loss, verifying at the end that the result is an exact integer.
- **Answer**: `24947355373338`

## Part 2

- **File**: `part2.py`
- **Approach**: `root` now requires its two children to yell equal numbers, and `humn` is the unknown variable to solve for. Because `humn` appears on only one side of each expression along the path from `root` to `humn`, we:
  1. Determine which branch of `root` contains `humn` (`has_humn`) and evaluate the constant branch with exact `fractions.Fraction` arithmetic.
  2. Walk down the branch containing `humn`, inverting each binary operation (`+`, `-`, `*`, `/`) against the constant sibling to propagate the required target value down to `humn`.
  3. Verify the resulting integer by substituting it back into `humn` and checking that both children of `root` evaluate to the exact same value.
- **Answer**: `3876907167495`
