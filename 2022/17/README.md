# Advent of Code 2022 - Day 17: Pyroclastic Flow

## Approach

### Part 1 ([part1.py](part1.py))
- Represent each horizontal row of the 7-unit-wide chamber as a 7-bit integer bitmask (bit `0` is the left column `x = 0`, bit `6` is the right column `x = 6`), with row `0` initialized to `0b1111111` as the solid floor.
- Represent each of the five rock shapes as a tuple of row bitmasks from bottom to top, pre-shifted to start two units from the left wall (`x = 2`).
- For each of the 2,022 rocks, spawn it at `y = highest + 4` and alternate between:
  1. **Jet push**: shift all rock row masks right (`<< 1`, checking bit `6` for the right wall) or left (`>> 1`, checking bit `0` for the left wall) if no shifted row collides with the chamber.
  2. **Downward fall**: decrement `y` if no rock row collides with `chamber[y - 1 + dy]`; otherwise, OR the rock masks into `chamber`, update `highest`, and move to the next rock.

**Answer**: `3161`

### Part 2 ([part2.py](part2.py))
- Simulating `1,000,000,000,000` rocks directly is infeasible, so we detect an exact repeating cycle in the simulation state.
- Because falling rocks can only move left, right, and down (never up), any empty cell unreachable from `y = highest + 1` via downward and horizontal moves can never be entered by future rocks.
- Before spawning each rock, compute the exact **reachable empty-cell profile** using a downward + horizontal bitmask flood fill starting from `y = highest` until no cells remain reachable (`reach == 0`).
- Key the state by `(rock_num % 5, jet_idx, reachable_profile)` and record `(rock_num, highest)` along with the tower height history `heights[k]`.
- When a state repeats after `cycle_len = rock_num - prev_rock_num` rocks with height gain `cycle_height = highest - prev_highest`, skip `num_cycles = (num_rocks - rock_num) // cycle_len` full cycles and look up the remaining `rem = (num_rocks - rock_num) % cycle_len` rocks directly from `heights[prev_rock_num + rem] - prev_highest`.

**Answer**: `1575931232076`
