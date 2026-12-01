# Advent of Code 2016 — Day 1: No Time for a Taxicab

## Part 1

We start at the origin `(0, 0)` facing North and follow a sequence of turn-and-walk instructions (`L<n>` or `R<n>`).

- Represent headings as an ordered cycle of unit vectors `[(0, 1), (1, 0), (0, -1), (-1, 0)]` (North, East, South, West).
- Turning right (`R`) increments the direction index modulo 4; turning left (`L`) decrements it modulo 4.
- For each instruction, update the position by `dx * steps`, `dy * steps`.
- The shortest grid path back to the start is the Manhattan distance `|x| + |y|`.

**Answer:** `246` (`part1.py`)

## Part 2

Instead of only tracking endpoints of each segment, we need the first grid intersection visited twice along the entire walk.

- Maintain a `visited` set initialized with `{(0, 0)}`.
- Step one block at a time (`steps` iterations per instruction), checking whether `(x, y)` is already in `visited` before adding it.
- Return the Manhattan distance `|x| + |y|` of the first repeated coordinate.

**Answer:** `124` (`part2.py`)
