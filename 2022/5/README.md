# Advent of Code 2022 - Day 5: Supply Stacks

## Overview

The input consists of two sections separated by a blank line:
1. An ASCII drawing of initial crate stacks (from top to bottom) followed by a line of stack numbers.
2. A sequence of rearrangement instructions of the form `move <count> from <src> to <dst>`.

To parse the initial stacks cleanly, we locate the column index of each stack number on the label line and scan the crate rows from bottom to top, pushing any alphabetic crate label at that column onto the corresponding stack (represented as a Python `list` with the top of the stack at the end).

## Part 1 (`part1.py`)

The CrateMover 9000 moves crates **one at a time**, reversing the order of any group of crates moved in a single instruction. For each instruction `move count from src to dst`, we pop from `stacks[src]` and append to `stacks[dst]` `count` times. Finally, we concatenate the top crate (`stacks[k][-1]`) of each stack in ascending stack order.

- **Answer**: `QPJPLMNNR`

## Part 2 (`part2.py`)

The CrateMover 9001 picks up and moves `count` crates **all at once**, preserving their relative order. Instead of popping one by one, we slice `stacks[src][-count:]`, extend `stacks[dst]` with the slice, and delete `stacks[src][-count:]`. Again, the answer is formed by reading the top crate of each stack.

- **Answer**: `BQDNWJPVJ`
