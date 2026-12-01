# 2024 Day 19: Linen Layout

## Overview

Given an unlimited supply of available towel stripe patterns and a list of desired towel designs, determine which designs can be formed by concatenating available patterns and how many distinct arrangements exist.

## Part 1

For each desired design of length $n$, we use bottom-up dynamic programming (`dp[0..n]`) where `dp[i]` is `True` if the prefix `design[:i]` can be formed from available patterns:

- Base case: `dp[0] = True`.
- Transition: `dp[i] = True` if there exists `1 <= length <= min(i, max_pattern_len)` such that `dp[i - length]` is `True` and `design[i - length : i]` is in the set of available patterns.

We count how many designs have `dp[n] == True`.

- **Solution**: `part1.py`
- **Answer**: `209`

## Part 2

Extending the same dynamic programming structure from boolean reachability to counting, `dp[i]` stores the total number of distinct ways to form the prefix `design[:i]`:

- Base case: `dp[0] = 1`.
- Transition: `dp[i]` is the sum of `dp[i - length]` over all `1 <= length <= min(i, max_pattern_len)` where `design[i - length : i]` is an available pattern.

Summing `dp[n]` across all desired designs gives the total number of arrangements.

- **Solution**: `part2.py`
- **Answer**: `777669668613191`
