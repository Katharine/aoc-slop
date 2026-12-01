# 2018 Day 8: Memory Maneuver

## Problem Summary

The input is a flat list of space-separated integers encoding a rooted tree. Each node consists of:
1. A two-integer header: `(num_children, num_metadata)`.
2. `num_children` recursively encoded child nodes.
3. `num_metadata` integer metadata entries.

## Part 1 (`part1.py`)

We recursively parse the tree from a shared index cursor across the integer list. For each node, we read its header, recursively accumulate the metadata sums of all its child nodes, and add the sum of its own metadata entries.

- **Answer**: `40746`
- **Complexity**: $O(N)$ time and $O(H)$ recursion stack space, where $N$ is the number of integers in the input and $H$ is the tree height.

## Part 2 (`part2.py`)

Using the same single-pass recursive parser, each node now returns its computed *value*:
- If a node has no children (`num_children == 0`), its value is the sum of its metadata entries.
- If a node has children (`num_children > 0`), each metadata entry `m` is treated as a 1-based index into its list of child values; the node's value is the sum of `children[m - 1]` for all `1 <= m <= num_children` (counting duplicates and skipping out-of-range entries, including `0`).

- **Answer**: `37453`
- **Complexity**: $O(N)$ time and $O(N)$ space (storing child value lists along active recursion frames).
