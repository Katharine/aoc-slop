# Advent of Code 2015 - Day 20: Infinite Elves and Infinite Houses

## Problem Summary

Infinitely many elves (numbered `1, 2, 3, ...`) deliver presents to infinitely many houses (numbered `1, 2, 3, ...`). Elf `e` visits every `e`-th house (`e, 2e, 3e, ...`). Given a target number of presents (`33100000`), find the lowest house number receiving at least that many presents.

## Part 1

Each Elf `e` visits all multiples of `e` and delivers `10 * e` presents per house, so house `n` receives `10 * sigma(n)` presents (where `sigma(n)` is the sum of all positive divisors of `n`).

- **Approach** ([part1.py](part1.py)): Because house `limit = ceil(target / 10)` receives at least `target` presents from Elf `limit` alone, the answer is guaranteed to be `<= limit`. We run a sieve over a NumPy array of size `limit + 1`, adding `10 * elf` to slice `presents[elf::elf]` for each `elf` from `1` to `limit`, and return `np.argmax(presents >= target)`.
- **Answer**: `776160`

## Part 2

Each Elf `e` stops after visiting `50` houses (`e, 2e, ..., 50e`), and delivers `11 * e` presents at each house.

- **Approach** ([part2.py](part2.py)): Using upper bound `limit = ceil(target / 11)`, we run the same NumPy sieve while capping each elf's slice to its first 50 multiples: `presents[elf : 50 * elf + 1 : elf] += elf * 11`. Then `np.argmax(presents >= target)` yields the lowest qualifying house number.
- **Answer**: `786240`
