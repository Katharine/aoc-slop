# Advent of Code 2021 — Day 25: Sea Cucumber

## Part 1

Two herds of sea cucumbers—east-facing (`>`) and south-facing (`v`)—share a toroidal grid that wraps around horizontally and vertically. In each step:

1. Every east-facing sea cucumber (`>`) simultaneously checks if the cell immediately to its east (`(r, (c + 1) % W)`) is empty (`.`); all that can move do so simultaneously.
2. Seeing the updated grid, every south-facing sea cucumber (`v`) simultaneously checks if the cell immediately to its south (`((r + 1) % H, c)`) is empty (`.`); all that can move do so simultaneously.

In [part1.py](part1.py), the grid is represented as two NumPy boolean masks (`east` and `south`). Each half-step checks occupancy with `empty = ~(east | south)`, finds movable cucumbers via `np.roll(empty, -1, axis=...)`, and updates positions simultaneously via `np.roll(can_move, 1, axis=...)`. We iterate until a step produces no movement in either herd.

- **Answer**: `560`

## Part 2

As the final puzzle of Advent of Code 2021, Part 2 requires no additional computation—once Part 1 is solved along with all 49 prior stars for the year, the 50th star is claimed directly (`done`) to remotely start the sleigh.
