# 2018 Day 12: Subterranean Sustainability

## Overview

We simulate a 1D cellular automaton over an infinite row of numbered pots, where each pot's state in the next generation depends on its 5-pot neighborhood (`LLCRR => N`).

## Part 1 (`part1.py`)

- Represent the active plants as a `set[int]` of pot indices and store the set of 5-character patterns that produce `#`.
- For each generation (since `..... => .`), only pot indices in `[min(pots) - 2, max(pots) + 2]` can possibly produce a plant.
- Simulate 20 generations and sum the indices of all pots containing a plant.
- **Answer:** `2840`

## Part 2 (`part2.py`)

- Directly simulating `50_000_000_000` generations is infeasible, so we exploit translation invariance of the automaton rules.
- At each generation, we normalize the plant layout by subtracting `min(pots)` from all plant indices and record `(generation, min_pot)` in a lookup dictionary keyed by the normalized shape.
- Once a normalized shape repeats with period `period = gen - prev_gen` and shift `shift_per_period = lo - prev_lo`, we fast-forward all remaining full periods (`full_periods, rem = divmod(generations - gen, period)`), simulate the remaining `rem` steps directly, and add `full_periods * shift_per_period * len(pots)` to the final pot sum.
- **Answer:** `2000000001684`
