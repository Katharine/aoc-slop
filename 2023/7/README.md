# 2023 Day 7: Camel Cards

## Overview

In Camel Cards, we sort a list of 5-card hands from weakest to strongest and compute total winnings as $\sum_{r=1}^{N} r \cdot \text{bid}_r$.

## Part 1 (`part1.py`)

Each hand's strength is represented as a lexicographical sort key `(counts, cards)`:

- **`counts`**: The frequency counts of distinct card labels in the hand, sorted descending (e.g., `(5,)` for five of a kind, `(4, 1)` for four of a kind, `(3, 2)` for full house, ..., `(1, 1, 1, 1, 1)` for high card). Standard tuple comparison naturally matches the exact hierarchy of hand types.
- **`cards`**: A 5-tuple of individual card ranks mapped from `23456789TJQKA` (weakest to strongest) to break ties left-to-right.

Sorting all hands by this key and summing `rank * bid` yields **252295678**.

## Part 2 (`part2.py`)

With `J` acting as a wildcard joker for hand types while becoming the weakest individual card (`J23456789TQKA`) for tie-breaking:

- Count non-joker card frequencies and add all `J` cards to the highest-frequency non-joker card (handling `JJJJJ` directly as `(5,)`). Adding every joker to the most common card always maximizes the sorted count tuple lexicographically.
- Use the updated `J`-lowest card ranking for the tie-breaker tuple.

Sorting and summing `rank * bid` yields **250577259**.

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2023/7/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2023/7/part2.py
```
