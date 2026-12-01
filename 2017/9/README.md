# Advent of Code 2017 - Day 9: Stream Processing

## Overview

The puzzle input is a single stream of nested groups (`{...}`) containing other groups and garbage (`<...>`). Inside garbage, `!` cancels the immediately following character (including `>` or another `!`), and `<`, `{`, `}` have no special meaning.

## Part 1 (`part1.py`)

We scan the stream in a single linear pass ($O(n)$ time, $O(1)$ space) maintaining two state variables:
- `in_garbage`: whether the parser is currently inside `<...>`.
- `depth`: current nesting depth of open `{` groups.

Transitions:
- While `in_garbage` is `True`:
  - `!`: advance the index by 2 to skip both `!` and the canceled character.
  - `>`: set `in_garbage = False`.
  - Any other character: ignore.
- While `in_garbage` is `False`:
  - `{`: increment `depth` and add `depth` to `total_score`.
  - `}`: decrement `depth`.
  - `<`: set `in_garbage = True`.

- **Answer**: `13154`

## Part 2 (`part2.py`)

Using the same single-pass state machine, we count every character encountered while `in_garbage` is `True` that is neither the closing `>` nor a `!` cancelation pair (neither the `!` nor the character it cancels).

- **Answer**: `6369`
