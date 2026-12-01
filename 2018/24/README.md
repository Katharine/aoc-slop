# 2018 Day 24: Immune System Simulator 20XX

## Problem Summary

Two armies—the **Immune System** and the **Infection**—consist of groups of identical units with hit points, attack damage, attack type, initiative, and optional weaknesses (2× damage) and immunities (0× damage). Each round of combat has two phases:

1. **Target selection**: In descending order of `(effective_power, initiative)`, where `effective_power = units * attack_damage`, each group selects at most one untargeted enemy group maximizing `(damage_dealt, target.effective_power, target.initiative)`, skipping selection if no enemy can take positive damage.
2. **Attacking**: In descending order of `initiative`, each surviving group deals damage (recomputing its current `effective_power` if it took losses earlier in the round) to its chosen target, killing `damage // target.hp` whole units.

Combat continues until only one army remains (or a stalemate occurs where no units are killed in an entire round).

## Solutions

- **Part 1** (`part1.py`): Parses both armies into `Group` records and runs the round-by-round combat simulation until one army is eliminated, returning the remaining unit count of the winning army (**33551**).
- **Part 2** (`part2.py`): Searches linearly upward from `boost = 1` (since target selection order can make combat outcomes non-monotonic in boost), adding `boost` to every Immune System group's `attack_damage`. Crucially, stalemates (rounds with zero total units killed, such as at `boost = 76` for this input) are detected and treated as non-wins. Returns the Immune System's remaining units at the smallest winning boost (`boost = 77`, **760** units).
