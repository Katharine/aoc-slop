# Advent of Code 2020 - Day 2: Password Philosophy

## Problem Overview

Each line of input specifies a password policy and a password in the format:

```text
<n1>-<n2> <char>: <password>
```

We parse each line with a regular expression (`^(\d+)-(\d+) ([a-z]): (\S+)$`) and count how many passwords satisfy the policy under two different interpretations.

## Part 1 (`part1.py`)

Under the first interpretation, `<n1>` and `<n2>` are the inclusive minimum and maximum number of times `<char>` must appear in `<password>`.

- Count occurrences with `password.count(char)` and check `low <= count <= high`.
- Runs in $O(N)$ time in the total length of the input.
- **Answer:** `564`

## Part 2 (`part2.py`)

Under the second interpretation, `<n1>` and `<n2>` are 1-indexed character positions in `<password>`, and **exactly one** of those two positions must equal `<char>`.

- Convert to 0-indexed positions (`pos1 - 1` and `pos2 - 1`) and check `(password[pos1 - 1] == char) != (password[pos2 - 1] == char)` (logical XOR).
- Runs in $O(L)$ time for $L$ lines (constant-time character lookups per line).
- **Answer:** `325`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2020/2/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2020/2/part2.py
```
