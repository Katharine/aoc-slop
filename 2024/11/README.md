# Advent of Code 2024 - Day 11: Plutonian Pebbles

## Problem Summary

Given a line of stones each engraved with an integer, on every blink each stone simultaneously transforms according to the first matching rule:

1. `0` becomes `1`.
2. A number with an even number of decimal digits splits into two stones: the left half and right half of its digits (with leading zeroes removed).
3. Otherwise, the stone's value is multiplied by `2024`.

- **Part 1**: Count the total number of stones after `25` blinks.
- **Part 2**: Count the total number of stones after `75` blinks.

## Solution Approach

Although the problem emphasizes that stone order is preserved, each stone evolves completely independently of its neighbors and only the total stone count is needed. Because many stones collapse into identical small integers (especially single-digit values and powers/multiples of `2024`), tracking a frequency map (`collections.Counter`) of `{stone_value: count}` instead of a list of individual stones avoids exponential blowup.

On each blink, every distinct `stone_value` with multiplicity `n` adds `n` to its resulting value(s) in the next `Counter`. After `k` blinks, the answer is `sum(counts.values())`.

- [part1.py](part1.py): Runs the `Counter`-based transition for `25` blinks (`203953`).
- [part2.py](part2.py): Runs the same `Counter`-based transition for `75` blinks and cross-checks against a memoized recursive formulation `count_stone(stone, blinks)` (`242090118578155`).

## Answers

- **Part 1**: `203953`
- **Part 2**: `242090118578155`
