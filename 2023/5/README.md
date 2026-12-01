# 2023 Day 5: If You Give A Seed A Fertilizer

## Problem Summary

The almanac lists initial seeds and a sequence of seven piecewise-linear range maps (`seed-to-soil`, `soil-to-fertilizer`, ..., `humidity-to-location`). Each rule `(dst, src, length)` translates any value in `[src, src + length)` by an offset of `dst - src`; values not covered by any rule map to themselves.

## Part 1 (`part1.py`)

Each number on the `seeds:` line is treated as a single seed ID. We parse the seven map sections and pass each seed through every map in sequence, scanning for the matching range rule (or keeping the value unchanged if none matches), and take the minimum resulting location number.

- **Answer**: `173706076`

## Part 2 (`part2.py`)

The `seeds:` line instead encodes pairs `(start, length)` representing half-open seed intervals `[start, start + length)`, spanning hundreds of millions of seeds—too many to evaluate individually.

Instead of mapping individual numbers, we propagate half-open intervals `[lo, hi)` through each map:
1. Sort each map's rules by source start (`(src, src + length, dst - src)`).
2. For each active interval `[lo, hi)`, sweep across the sorted rules:
   - Any portion before a rule's `src` is emitted unmapped (`[lo, src)`).
   - Any overlapping portion `[lo, min(hi, src_end))` is shifted by `offset = dst - src`.
   - Any remaining tail after all overlapping rules is emitted unmapped (`[lo, hi)`).
3. After applying all seven maps, the minimum `lo` across the resulting location intervals is the lowest possible location number.

- **Answer**: `11611182`
