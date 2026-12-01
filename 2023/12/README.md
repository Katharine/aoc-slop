# 2023 Day 12: Hot Springs

## Problem Summary

Each line of input contains a spring condition record made of operational (`.`), damaged (`#`), and unknown (`?`) springs, along with a list of contiguous damaged-spring group sizes in order. The goal is to count how many valid ways the `?` positions can be filled to match the group sizes exactly, and sum those counts across all rows.

- **Part 1**: Count valid arrangements for each row as given.
- **Part 2**: Unfold each row by repeating the spring pattern 5 times joined by `?`, and repeating the group list 5 times, then count valid arrangements.

## Approach

Both parts use top-down memoized dynamic programming (`functools.cache`) on `(i, g_idx)`, where `i` is the current index in the pattern (not currently inside a `#` run) and `g_idx` is the index of the next damaged group to place:

- **Base cases**:
  - When all groups are placed (`g_idx == len(groups)`), return `1` if no `#` remains in `pattern[i:]`, else `0`.
  - Otherwise, if `i >= len(pattern)`, return `0`.
- **Transitions**:
  - If `pattern[i]` is `.` or `?`, treat position `i` as operational and add `dp(i + 1, g_idx)`.
  - If `pattern[i]` is `#` or `?`, try placing group `g = groups[g_idx]` starting at `i`. This is valid when `i + g <= len(pattern)`, none of `pattern[i : i + g]` is `.`, and either `i + g == len(pattern)` or `pattern[i + g] != '#'`. When valid, skip past the separating operational spring and add `dp(i + g + 1, g_idx + 1)`.

This runs in $O(N \cdot K)$ states per row (with $N$ the pattern length and $K$ the number of groups), easily handling the 5x unfolded records in Part 2.

## Answers

- **Part 1**: `7407` (`part1.py`)
- **Part 2**: `30568243604962` (`part2.py`)
