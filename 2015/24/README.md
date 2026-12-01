# Advent of Code 2015 - Day 24: It Hangs in the Balance

## Problem Summary

Given a list of distinct package weights, we must partition all packages into equal-weight groups such that the first group (the passenger compartment) has:

1. As few packages as possible.
2. Among configurations achieving the minimum package count, the smallest **quantum entanglement** (the product of the weights in the first group).

- **Part 1**: Partition into **3** equal-weight groups.
- **Part 2**: Partition into **4** equal-weight groups.

## Approach

Let `target = sum(weights) // num_groups`.

1. **Search by increasing first-group size `k`**: Starting from `k = 1`, generate all `k`-element combinations of package weights that sum to `target`.
2. **Sort by quantum entanglement**: Once a size `k` produces at least one candidate, sort those candidates by `math.prod(c)` in ascending order.
3. **Verify remaining partitionability (`can_partition`)**: For each candidate in increasing QE order, verify that the remaining packages can actually be split into `num_groups - 1` equal-weight groups of weight `target`:
   - For 2 remaining groups (Part 1), a single bitset subset-sum DP checks whether any subset of the remaining packages sums to `target`.
   - For 3 remaining groups (Part 2), fix the largest remaining package in the next group (breaking symmetry), search for a valid group summing to `target`, and recursively check the remaining 2 groups with the bitset DP.
4. The first candidate that passes verification gives the optimal quantum entanglement.

## Solutions & Answers

- **Part 1** (`part1.py`): `10723906903`
- **Part 2** (`part2.py`): `74850409`
