# 2018 Day 17: Reservoir Research

## Approach

We model the 2D vertical cross-section of sand (`.`), clay (`#`), flowing water (`|`), and settled water (`~`) on a compact `bytearray` grid covering `y` from `0` to `max_y` and `x` from `min(min_x, 500) - 2` to `max(max_x, 500) + 2`.

The steady state of the water flow is the unique least fixed point of three monotone transitions (`.` → `|` → `~`):

1. **Fall**: A flowing cell `(x, y)` with `y < max_y` turns `(x, y + 1)` from `.` into `|`.
2. **Spread**: A flowing cell `(x, y)` supported below by clay (`#`) or settled water (`~`) spreads horizontally to the left and right across supported cells until it either hits clay (`#`) or steps onto an unsupported cell, which then falls downward.
3. **Settle**: When a horizontal spread from `(x, y)` hits clay (`#`) on both the left and right ends with solid support underneath every cell between the walls, the entire span becomes settled water (`~`). Any flowing cells (`|`) directly above the newly settled row are re-queued so rising water levels properly handle nested reservoirs, inner pillars, and merging streams.

Because every cell transitions at most twice, the worklist simulation runs in linear time relative to the reachable grid area and avoids Python recursion limits.

## Part 1

Count all tiles marked either flowing (`|`) or settled (`~`) within the scanned `y` bounds `min_y <= y <= max_y`.

- Answer: `26910` ([part1.py](part1.py))

## Part 2

After the spring runs dry, only water at rest (`~`) remains retained. Count all settled tiles (`~`) within `min_y <= y <= max_y`.

- Answer: `22182` ([part2.py](part2.py))
