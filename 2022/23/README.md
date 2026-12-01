# Advent of Code 2022 - Day 23: Unstable Diffusion

## Problem Summary

A group of Elves spreads out across an infinite 2D grid over a sequence of rounds. Each round has two phases:

1. **Proposal phase**: Each Elf checks its 8 adjacent neighbors. If all 8 are empty, it stays put. Otherwise, it checks four cardinal directions in a rotating priority order (`N, S, W, E`, rotating by one each round) and proposes moving one step in the first direction whose three adjacent tiles (orthogonal + two diagonals) are all empty.
2. **Movement phase**: Each Elf moves to its proposed destination if and only if no other Elf proposed the same destination.

## Solution

- **Part 1 (`part1.py`)**: Represents Elf positions as a `set[tuple[int, int]]`, simulates 10 rounds using a dictionary mapping proposed destinations to proposing Elves, and computes the empty ground tiles inside the axis-aligned bounding box: `(max_r - min_r + 1) * (max_c - min_c + 1) - len(elves)`.
  - **Answer**: `4049`
- **Part 2 (`part2.py`)**: Continues simulating rounds until no Elf moves and returns the 1-indexed round number. To speed up the ~1000-round simulation in Python, coordinates `(r, c)` are packed into single integers (`r * 100_000 + c`), all 8 neighbor checks are performed once per Elf, collisions are tracked with a `None` sentinel instead of allocating lists, and the position set is updated in place.
  - **Answer**: `1021`
