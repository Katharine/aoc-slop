# Advent of Code 2024 - Day 15: Warehouse Woes

## Problem Summary

A robot (`@`) moves through a warehouse grid containing walls (`#`) and boxes (`O`), following a sequence of directional moves (`^`, `v`, `<`, `>`). Pushing boxes succeeds only if none of the pushed boxes or the robot hits a wall. After all moves complete, we compute the sum of all boxes' GPS coordinates (`100 * row + col`).

## Part 1 (`part1.py`)

For each move `(dr, dc)`:
- If the next cell `(nr, nc)` is `#`, the move is ignored.
- If it is `.`, the robot moves to `(nr, nc)`.
- If it is `O`, we scan forward along `(dr, dc)` past contiguous `O` tiles until we hit either `.` or `#`. If we hit `.`, shifting the whole line of boxes forward is equivalent to placing an `O` at that `.`, clearing `(nr, nc)` to `.`, and moving the robot to `(nr, nc)`.

After simulating all moves, we sum `100 * r + c` over all `O` positions.

- **Answer**: `1511865`

## Part 2 (`part2.py`)

The map is doubled horizontally (`#` -> `##`, `O` -> `[]`, `.` -> `..`, `@` -> `@.`), while the robot remains 1 tile wide. Vertical pushes can now cascade into branching trees of overlapping wide boxes.

For each move `(dr, dc)`:
- Represent each wide box by its left bracket coordinate `(br, bc)`.
- When the robot pushes into `[` or `]`, run a BFS starting from that box to collect all transitively pushed boxes into `visited`.
- For each box `(br, bc)` in the queue, inspect the two destination cells `(br + dr, bc + dc)` and `(br + dr, bc + 1 + dc)`:
  - If either hits `#`, the entire push is blocked and nothing moves.
  - If either hits `[` or `]`, add the corresponding box's left coordinate to `visited` and enqueue it if unseen (this naturally handles both horizontal and vertical pushes uniformly).
- If unblocked, clear all cells of boxes in `visited` to `.`, then write `[` and `]` at each shifted coordinate `(br + dr, bc + dc)` and `(br + dr, bc + dc + 1)`, and advance the robot.

Finally, sum `100 * r + c` over all `[` coordinates.

- **Answer**: `1519991`
