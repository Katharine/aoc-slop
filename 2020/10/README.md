# Advent of Code 2020 - Day 10: Adapter Array

## Part 1

To use every adapter in a single chain from the charging outlet (`0` jolts) to the device's built-in adapter (`max(adapters) + 3` jolts), the adapters must be connected in ascending order of joltage rating.

- Parse all adapter ratings and sort them ascending.
- Construct the full chain `[0] + sorted_adapters + [max_adapter + 3]`.
- Count the consecutive differences between adjacent ratings using `collections.Counter`.
- Multiply the count of `1`-jolt differences by the count of `3`-jolt differences.

**Answer:** `2484`

## Part 2

To count the total number of distinct valid adapter arrangements from `0` to `max(adapters) + 3`, use dynamic programming over the sorted ratings:

- Let `ways[x]` be the number of valid chains ending at joltage `x`, with base case `ways[0] = 1`.
- For each rating `x` in ascending order (including the built-in device adapter `target = max(adapters) + 3`), any valid predecessor must have joltage `x - 1`, `x - 2`, or `x - 3`:
  `ways[x] = ways.get(x - 1, 0) + ways.get(x - 2, 0) + ways.get(x - 3, 0)`
- The answer is `ways[target]`.

This runs in $O(n \log n)$ time for sorting and $O(n)$ time for the DP pass.

**Answer:** `15790581481472`
