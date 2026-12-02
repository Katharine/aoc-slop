# Day 2: Fulminating Farmland

## Problem Summary

A robot follows a repeating sequence of six colored waypoints: `r`, `o`, `y`, `g`, `b`, `v` (indices `0..5`), starting at `r` (index `0`). Each instruction in the program moves the robot forward to the very next waypoint of that color.

## Part 1

Simulate each instruction directly in [part1.py](part1.py):
- Track the current color index `pos` (initially `0` for `r`).
- For each character in the program, compute `dist = (target - pos) % 6`, replacing `0` with `6` since the robot must advance to the next matching waypoint.
- Accumulate `dist` and update `pos = target`.

## Part 2

In [part2.py](part2.py), the instructions may be rearranged arbitrarily, and at each step we greedily choose the remaining color that produces the maximum forward distance:
- Count the occurrences of each color using `collections.Counter`.
- From the current position `pos`, check distances `6, 5, 4, 3, 2, 1` in descending order, corresponding to target index `(pos + dist) % 6`.
- Pick the first color with remaining count `> 0`, decrement its count, add `dist` to the total, and update `pos`.

## Answers

- **Part 1:** `3577`
- **Part 2:** `5947`
