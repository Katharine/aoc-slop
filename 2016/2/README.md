# Advent of Code 2016 - Day 2: Bathroom Security

## Overview

Each line of the input is a sequence of directional moves (`U`, `D`, `L`, `R`) on a keypad. Starting from button `5` on the first line (and from the previously pressed button on each subsequent line), we step in the given direction whenever an adjacent button exists and ignore moves that would leave the keypad. The button reached at the end of each line forms one character of the bathroom code.

## Part 1 (`part1.py`)

Uses a standard 3×3 keypad (`1`–`9`), starting at coordinates `(1, 1)` (`5`). For each instruction character, we compute `(nr, nc)` and update `(r, c)` only if `0 <= nr < 3` and `0 <= nc < 3`. After processing each line, we append `KEYPAD[r][c]` to the code.

- **Answer**: `95549`

## Part 2 (`part2.py`)

Uses a diamond-shaped keypad embedded in a 5×5 grid (`1`–`9`, `A`–`D`), with empty positions represented as `.`:

```text
..1..
.234.
56789
.ABC.
..D..
```

Starting at `(2, 0)` (`5`), we apply each move only if the target cell is in bounds and not `.`. Recording the button at the end of each line produces the hexadecimal bathroom code.

- **Answer**: `D87AD`

## Usage

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2016/2/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2016/2/part2.py
```
