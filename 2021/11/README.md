# Advent of Code 2021 - Day 11: Dumbo Octopus

## Problem Summary

We are given a 10×10 grid of bioluminescent octopuses, each with an initial energy level from `0` to `9`. During each simulation step:

1. Every octopus's energy level increases by `1`.
2. Any octopus with an energy level greater than `9` flashes, increasing the energy level of all 8 orthogonally and diagonally adjacent octopuses by `1`. Any neighbor whose energy level then exceeds `9` also flashes, propagating in a chain reaction. Each octopus can flash at most once per step.
3. Every octopus that flashed during the step has its energy level reset to `0`.

## Solution

Both parts share the same step simulation using a breadth-first queue (`collections.deque`) and a `flashed` set to ensure each cell flashes at most once per step:

- Increment every cell by `1`, enqueuing and marking any cell with energy `> 9`.
- Pop flashing cells from the queue, increment all in-bounds 8-neighbors, and enqueue/mark any neighbor that crosses `9` for the first time in this step.
- Reset all cells in `flashed` to `0` and return `len(flashed)`.

### Part 1 ([part1.py](part1.py))

Run the simulation for 100 steps and sum the number of flashes across all steps.

- **Answer:** `1625`

### Part 2 ([part2.py](part2.py))

Continue stepping until every octopus in the grid flashes on the same step (`flashes == rows * cols`) and return the 1-indexed step number.

- **Answer:** `244`
