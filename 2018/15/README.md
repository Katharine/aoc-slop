# Advent of Code 2018 — Day 15: Beverage Bandits

## Problem Summary

A turn-based grid combat simulation between Elves (`E`) and Goblins (`G`) in a cavern of walls (`#`) and open tiles (`.`). Each unit begins with 200 HP and 3 attack power. In each round, surviving units take turns in reading order `(row, col)` of their positions at the start of the round:

1. **Target check**: If no enemy units remain alive, combat ends immediately (without completing the current round).
2. **Movement**: If not already orthogonally adjacent to an enemy, the unit finds all open squares adjacent to any enemy, selects the nearest reachable square (breaking ties in reading order), and takes one step along a shortest path toward it (breaking ties for the first step in reading order).
3. **Attack**: If orthogonally adjacent to one or more enemies, the unit attacks the adjacent enemy with the fewest HP (breaking ties in reading order). Units reduced to `<= 0` HP die immediately and vacate their square.

The battle outcome is `full_rounds * sum(remaining_hp)`.

## Solution

### Part 1 ([part1.py](part1.py))

- `simulate()` runs the exact combat rules on a parsed wall set and `occupied` position map (`(r, c) -> Unit`).
- `choose_step()` performs a single level-by-level BFS starting from the unit's four orthogonal neighbors in reading order `(-1, 0), (0, -1), (0, 1), (1, 0)`, carrying each path's `first_step` along with the queue state. Because all nodes at distance `d` reachable via an earlier `first_step` are expanded before those reachable only via a later `first_step`, the first visit to any square at minimum distance automatically records the reading-order-minimal first step. Once a BFS level hits one or more in-range squares, we pick the square first in reading order and return its recorded `first_step`.
- **Result**: Goblins win after 95 full rounds with 2562 total HP remaining → **`243390`**.

### Part 2 ([part2.py](part2.py))

- Reuses `simulate(data, elf_ap=elf_ap, stop_on_elf_death=True)` and searches linearly upward from `elf_ap = 4` (avoiding any monotonicity assumptions about battle dynamics) until the Elves win with zero deaths.
- Early-exiting as soon as any Elf dies keeps the search very fast.
- **Result**: At attack power 13, Elves win without losses after 54 full rounds with 1109 total HP remaining → **`59886`**.

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2018/15/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2018/15/part2.py
```
