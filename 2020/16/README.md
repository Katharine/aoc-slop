# Advent of Code 2020 - Day 16: Ticket Translation

## Overview

Given a list of ticket field validation rules (each specifying two inclusive integer ranges), our own ticket, and a list of nearby tickets, we first identify invalid values across nearby tickets and then deduce which column corresponds to each field.

## Part 1 (`part1.py`)

We parse all field rules into inclusive `(low, high)` ranges and collect all ranges across all fields. For every value on every nearby ticket, if it does not fall within any rule's range, we add it to the ticket scanning error rate.

- **Answer**: `26009`

## Part 2 (`part2.py`)

1. **Filter valid tickets**: Discard any nearby ticket containing a value that fails all field rules, and include our own ticket in the valid set.
2. **Candidate columns**: For each field, compute the set of column indices where every valid ticket's value at that column satisfies the field's ranges.
3. **Constraint propagation**: Iteratively assign any field that has only one remaining candidate column (or any column matching only one remaining field), removing the assigned column from all other fields' candidate sets until all 20 fields are uniquely mapped.
4. **Product of `departure` fields**: Multiply the six values on our ticket whose mapped field names start with `departure`.

- **Answer**: `589685618167`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2020/16/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2020/16/part2.py
```
