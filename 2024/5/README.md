# 2024 Day 5: Print Queue

## Problem Summary

We are given a set of page ordering rules `X|Y` (meaning if both `X` and `Y` appear in an update, `X` must be printed before `Y`) and a list of updates, each a sequence of page numbers.

## Part 1 (`part1.py`)

For each update, check whether it already obeys all applicable ordering rules by verifying that no pair of indices `i < j` has a reversed rule `(update[j], update[i])` in the rule set. Sum the middle page number (`update[len(update) // 2]`) across all valid updates.

- **Answer**: `4135`

## Part 2 (`part2.py`)

Filter to only the incorrectly-ordered updates. For each such update, construct the directed subgraph induced by the page numbers present in that update (ignoring rules involving missing pages, which also avoids any cycles in the global rule graph) and compute its topological order using Kahn's algorithm. Sum the middle page numbers of the reordered updates.

- **Answer**: `5285`
