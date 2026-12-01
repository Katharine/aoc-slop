# 2017 Day 5: A Maze of Twisty Trampolines, All Alike

## Problem Summary

We are given a list of integer relative jump offsets. Starting at index `0`, we repeatedly jump by the offset at the current index, modifying that offset after jumping, until the index moves outside the bounds of the list (`i < 0` or `i >= len(offsets)`). The goal is to count how many steps it takes to exit.

## Solutions

- **Part 1** (`part1.py`): Simulates the jumps directly in a `while` loop, incrementing the visited offset by `1` after each jump (`offsets[i] = offset + 1`). Answer: `359348`.
- **Part 2** (`part2.py`): Same simulation loop, except if the current offset is `3` or greater it is decremented by `1`, otherwise incremented by `1` (`offsets[i] = offset - 1 if offset >= 3 else offset + 1`). Answer: `27688760`.
