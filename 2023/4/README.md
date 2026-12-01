# Advent of Code 2023 - Day 4: Scratchcards

## Problem Summary

Each input line represents a scratchcard with two space-separated lists of numbers divided by `|`: the winning numbers and the numbers you have.

## Part 1 (`part1.py`)

For each card, we split on `:` and `|`, store the winning numbers in a set, and count how many of our numbers appear in that set (`matches`). A card with `matches > 0` contributes $2^{\text{matches} - 1}$ (`1 << (matches - 1)`) points; otherwise it contributes `0`. Summing across all cards gives the answer.

- **Answer**: `17803`

## Part 2 (`part2.py`)

Instead of awarding points, a card with `matches` matching numbers wins one copy of each of the next `matches` cards below it, and every copy behaves identically to its original.

We maintain an array `copies` initialized to `1` for every card `0..n-1`. Iterating in order, for card `i` with `matches` winning numbers, we add `copies[i]` to `copies[j]` for each `j` in `i + 1 .. min(n - 1, i + matches)`. The total number of scratchcards at the end is `sum(copies)`.

- **Answer**: `5554894`
