# Advent of Code 2022 - Day 1: Calorie Counting

## Problem Summary

The input consists of groups of integer calorie counts separated by blank lines, where each group represents the food items carried by one Elf.

## Part 1 (`part1.py`)

Split the input on blank lines (`\n\n`), sum the integer values in each group, and take the maximum across all groups.

- **Answer**: `69836`

## Part 2 (`part2.py`)

Compute the calorie total for each Elf in the same way, sort the totals in descending order, and sum the top three values.

- **Answer**: `207968`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2022/1/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2022/1/part2.py
```
