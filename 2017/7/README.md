# Advent of Code 2017 - Day 7: Recursive Circus

## Part 1

Each input line describes a program node with its name, weight, and an optional list of child programs balanced on its disc, forming a rooted tree.

The bottom program (the root of the tree) is the unique node that never appears in any other node's children list. Taking the set difference between all node names and all referenced child names yields the root (`dgoocsw`).

## Part 2

Every disc must have all of its immediate child sub-towers sum to the same total weight (node weight plus the sum of all descendant weights). Exactly one node has the wrong weight.

1. Recursively compute the total weight of every subtree rooted at each node.
2. Walk downward from the root tracking the expected target total weight for the current node:
   - While the current node's children do not all share the same subtree total weight, identify the single outlier child (the unique weight among 3+ children, or the unbalanced/mismatched child if there are 2) and descend into it with the sibling consensus weight as its `target_total`.
   - Once a node's children are all balanced with each other, that node itself is the misweighted program. Its corrected weight is `current_weight + (target_total - current_total)`.
3. Verify that updating that single node's weight balances every disc in the entire tree (`1275`).

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2017/7/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2017/7/part2.py
```
