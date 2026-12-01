# Advent of Code 2021 — Day 6: Lanternfish

## Problem Summary

Each lanternfish has an internal timer from `0` to `8`. Each day:
- Every fish with timer `> 0` decrements its timer by `1`.
- Every fish with timer `0` resets its timer to `6` and spawns a new fish with timer `8`.

We need to compute the total number of lanternfish after **80 days** (Part 1) and **256 days** (Part 2).

## Approach

Tracking individual fish grows exponentially and becomes infeasible well before 256 days. Instead, because fish with the same timer value behave identically, we maintain a 9-element frequency array `counts[0..8]` representing how many fish currently have each timer value.

On each day:
1. Save `spawning = counts[0]`.
2. Shift timers down by one (`counts = counts[1:] + [spawning]`), which places newly spawned fish at timer `8`.
3. Add `spawning` to `counts[6]` for the fish whose timers reset from `0` to `6`.

After `N` days, the answer is `sum(counts)`.

- **Time Complexity:** `O(M + N)`, where `M` is the number of initial fish and `N` is the number of simulated days (`80` or `256`).
- **Space Complexity:** `O(1)` (a fixed 9-element array).

## Solutions & Answers

- **Part 1 (`part1.py`):** `365131`
- **Part 2 (`part2.py`):** `1650309278600`
