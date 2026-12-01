# Advent of Code 2021 - Day 23: Amphipod

## Problem Summary

Amphipods of four types (`A`, `B`, `C`, `D` with movement costs `1`, `10`, `100`, `1000` per step) start in four side rooms connected to an 11-space hallway. The goal is to move all amphipods into their matching destination rooms (columns `2`, `4`, `6`, `8`) with minimum total energy under the movement restrictions:

- Amphipods cannot stop directly outside any room (hallway indices `2, 4, 6, 8`).
- An amphipod can only enter its own destination room, and only when that room contains no amphipods of other types.
- Once an amphipod stops in the hallway, it stays there until it can move into its destination room.

## Approach

Both parts are solved with the same generalized **A\* search** (`solve` in `part1.py`), parameterized by room depth (`2` for Part 1, `4` for Part 2):

- **State representation**: `(hallway, rooms)` where `hallway` is an 11-tuple and `rooms` is a 4-tuple of depth-tuples (`-1` for empty, `0..3` for `A..D`).
- **Greedy home moves**: Whenever any amphipod (either in the hallway or at the top of an unsettled room) has a clear hallway path to its clean destination room, moving it directly into the deepest empty slot of its destination room is always optimal and strictly frees space without increasing cost. Taking such moves immediately without branching greatly shrinks the search space.
- **Room-to-hallway branching**: When no direct home move is available, the top amphipod of each room that still contains a misplaced amphipod can move to any unobstructed valid hallway stop (`0, 1, 3, 5, 7, 9, 10`).
- **Admissible heuristic**: Sums the minimum remaining cost for every unsettled amphipod:
  - Horizontal distance to its destination column (plus a minimum 2-step detour for any amphipod in its own room that is blocking a misplaced amphipod beneath it).
  - Exit steps out of its current room.
  - Minimum entry steps into each destination room (`k * (k + 1) // 2` when `k` amphipods still need to enter that room).

### Part 1 (`part1.py`)

Runs the solver directly on the depth-2 puzzle input.

- **Answer**: `19046`

### Part 2 (`part2.py`)

Inserts the two folded rows (`#D#C#B#A#` and `#D#B#A#C#`) between the first and second amphipod rows of the input to form depth-4 rooms and reuses the same A\* solver.

- **Answer**: `47484`
