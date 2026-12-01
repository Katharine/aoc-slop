# Advent of Code 2020 — Day 18: Operation Order

## Overview

Each line of input is an arithmetic expression made of integers, `+`, `*`, and nested parentheses `(...)`. Both parts ask for the sum of the evaluated values across all lines, using non-standard operator precedence rules.

## Part 1 (`part1.py`)

In Part 1, `+` and `*` have equal precedence and associate left-to-right, while parentheses still override evaluation order.

We tokenize each expression with the regex `\d+|[+*()]` and parse it using a two-level recursive-descent parser:

- `parse_expr`: evaluates an atom and then folds subsequent `+` and `*` operations strictly from left to right.
- `parse_atom`: handles parenthesized sub-expressions (`(` followed by `parse_expr` and `)`) or integer literals.

**Answer:** `23507031841020`

## Part 2 (`part2.py`)

In Part 2, `+` has higher precedence than `*` (the reverse of standard arithmetic).

We extend the recursive-descent parser to three precedence levels:

- `parse_mul`: evaluates `parse_add` operands joined by `*`.
- `parse_add`: evaluates `parse_atom` operands joined by `+`.
- `parse_atom`: handles parenthesized sub-expressions (calling back into `parse_mul`) or integer literals.

**Answer:** `218621700997826`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2020/18/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2020/18/part2.py
```
