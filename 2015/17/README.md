# 2015 Day 17: No Such Thing as Too Much

## Problem Summary

Given a list of container capacities (where containers with identical capacities are still treated as distinct), fill combinations of containers completely to hold exactly `150` liters of eggnog.

## Solutions

### Part 1 ([`part1.py`](part1.py))

Count the total number of subsets of containers whose capacities sum to `150`.

This is solved with 1D subset-sum dynamic programming: `dp[s]` stores the number of container combinations summing to `s`. For each container capacity `c`, iterate `s` downwards from `150` to `c` and update `dp[s] += dp[s - c]`.

- **Answer**: `1304`

### Part 2 ([`part2.py`](part2.py))

Find the minimum number of containers needed to hold exactly `150` liters, and count how many combinations achieve `150` liters using that minimum number of containers.

This extends the dynamic programming state to two dimensions: `dp[k][s]` stores the number of ways to reach volume `s` using exactly `k` containers. After processing all containers, the answer is `dp[k][150]` for the smallest `k >= 1` with `dp[k][150] > 0`.

- **Answer**: `18`
