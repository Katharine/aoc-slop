# 2023 Day 14: Parabolic Reflector Dish

## Part 1

Each column can be processed independently when tilting north. Scanning top-to-bottom while tracking the next open landing row (`write_r`, initialized to `0`):

- A cube-shaped rock (`#`) resets `write_r = r + 1`.
- A rounded rock (`O`) settles at `write_r`, contributing `rows - write_r` to the north support load, and advances `write_r += 1`.

**Answer:** `105784`

## Part 2

A spin cycle tilts the platform north, west, south, and east in sequence. Because the platform has finitely many configurations and each spin cycle is deterministic, the grid eventually enters a repeating cycle.

We simulate full spin cycles while recording each serialized grid state's first-seen step index and its north load. As soon as a state repeats at step `step` (first seen at `start`), the cycle length is `period = step - start`, so the state after `1_000_000_000` cycles matches step `start + (1_000_000_000 - start) % period`, whose load we return directly.

**Answer:** `91286`
