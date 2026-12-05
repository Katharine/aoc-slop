# Day 5: Rhythmic Factory

## Overview

We simulate a "fancy microwave" whose screen starts at `0` and supports a list of buttons:
- `[A]`: Append digit(s) `A` to the displayed value (replacing `0` if currently `0`).
- `[*A]`: Multiply the displayed value by `A`.
- `[/A]`: Integer-divide the displayed value by `A` (floor division).
- `[A->B]`: Replace all occurrences of `A` in the decimal representation with `B`.
- `[oct]`: Convert the displayed value to its octal digits, interpreted as a new decimal value.
- `[bksp]`: Remove the rightmost digit (equivalent to `val // 10`).

## Part 1 (`part1.py`)

We want the sum of every distinct number reachable from `0` in at most 3 button presses.
A breadth-first search (BFS) of depth 3 from `0` tracks all visited numbers in a set and sums them at the end.

- Example result: `4268`
- Puzzle answer: `18957`

## Part 2 (`part2.py`)

With unlimited button presses, the microwave's screen is capped at 4 digits (`<= 9999`), and any button press that would produce a value above `9999` leaves the display unchanged.
Running an unbounded BFS from `0` over the bounded state space (`0..9999`) finds all reachable distinct numbers and sums them.

- Example result: `35332647`
- Puzzle answer: `40767683`
