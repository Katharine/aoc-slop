# 2017 Day 25: The Halting Problem

## Part 1

Simulate a Turing machine from the given blueprint on a tape initially filled with `0`s:

- Parse the starting state, total step count (`12208951`), and the transition rules for each state (`A`–`F`) and current tape value (`0` or `1`).
- Map state letters to integer IDs and store flat lookup tables (`write_tbl`, `move_tbl`, `next_tbl`) indexed by `(state << 1) | val` for fast inner-loop execution.
- Represent the infinite tape with a dynamically growing `bytearray` centered around the cursor position, prepending or extending when the cursor reaches either boundary.
- After executing the specified number of steps, return the diagnostic checksum (`sum(tape)`).

Running [part1.py](part1.py) gives **`4387`**.

## Part 2

Day 25 is the final puzzle of Advent of Code 2017. With all 49 prior stars collected and Part 1 solved, Part 2 awards the 50th star automatically upon rebooting the printer (`done`, 50/50 stars complete).
