# Advent of Code 2021 - Day 4: Giant Squid

## Overview

The puzzle simulates 5x5 Bingo boards against a fixed sequence of drawn numbers. Whenever a number is called, it is marked on every board where it appears. A board wins as soon as any complete row or column is marked (diagonals do not count). A winning board's score is the sum of its unmarked numbers multiplied by the number just called.

## Part 1 (`part1.py`)

We parse the comma-separated draw sequence and each 5x5 board, maintaining a parallel 5x5 boolean grid of marked cells per board. Processing drawn numbers in order, we mark matching cells on every board and check whether any row or column is completely marked. The first board to satisfy this condition immediately yields the answer: `unmarked_sum * num` (`33348`).

## Part 2 (`part2.py`)

Instead of stopping at the first winner, we track the set of boards that have already won (`won_boards`) and skip them on subsequent draws. Each time a remaining board completes a row or column, we add it to `won_boards` and record its score at that exact draw. Once all draws are processed (or all boards have won), the last recorded score is the score of the last board to win (`8112`).

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2021/4/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2021/4/part2.py
```
