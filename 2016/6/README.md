# Advent of Code 2016 - Day 6: Signals and Noise

## Problem Summary

We are given a list of fixed-length strings representing noisy repetitions of a message. To recover the original message, we inspect the character frequencies in each column (position) independently.

## Solution

- **Part 1** (`part1.py`): Transpose the input lines into columns using `zip(*lines)`, count character occurrences in each column with `collections.Counter`, and select the **most common** character (`most_common(1)[0][0]`) at each position.
  - Answer: `ikerpcty`

- **Part 2** (`part2.py`): Using the same column-wise frequency counts, select the **least common** character (`most_common()[-1][0]`) at each position instead.
  - Answer: `uwpfaqrq`

Both parts run in $O(R \cdot C)$ time, where $R$ is the number of rows and $C$ is the message length.

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2016/6/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2016/6/part2.py
```
