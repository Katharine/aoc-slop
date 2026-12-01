# 2016 Day 17: Two Steps Forward

## Problem Summary

Navigate a 4×4 grid of rooms from the top-left `(0, 0)` to the bottom-right vault `(3, 3)`. At each state `(r, c, path)`, the open doors in the current room are determined by the first four hexadecimal digits of `MD5(passcode + path)`, corresponding in order to Up (`U`), Down (`D`), Left (`L`), and Right (`R`). A door is open if its hex digit is in `b`–`f` (`>= 11`) and the move stays within the 4×4 grid. Paths terminate immediately upon reaching `(3, 3)`.

## Part 1

Find the shortest path to `(3, 3)`.

- Run a standard breadth-first search (BFS) over `(r, c, path)` starting from `(0, 0, "")` (`part1.py`).
- Because door states depend on the full path taken so far, rooms may be revisited via different paths, so each distinct path is its own node in the search tree.
- The first time BFS pops `(3, 3)`, its `path` is guaranteed to be shortest.

**Answer:** `RDRRULDDDR`

## Part 2

Find the length of the longest path that reaches `(3, 3)` (stopping as soon as `(3, 3)` is entered).

- Because each candidate door opens with probability `5/16` and boundary rooms have fewer than 4 doors, the expected branching factor is strictly less than 1, so the entire search tree is finite.
- Run an iterative depth-first search (DFS) over `(r, c, path)` (`part2.py`), checking the first two raw MD5 digest bytes directly via bit operations (`>= 11`) to avoid hex conversion overhead.
- Whenever `(3, 3)` is reached, record `max(longest, len(path))` and do not expand further from that state.

**Answer:** `392`
