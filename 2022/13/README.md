# 2022 Day 13: Distress Signal

## Problem Overview

Each packet is a nested list of integers formatted as valid JSON. We define a recursive three-way comparator `compare(left, right)` returning `-1` (right order), `0` (equal), or `1` (wrong order):

1. **Both integers**: compare numerically (`left < right` -> `-1`, `left > right` -> `1`, else `0`).
2. **One integer, one list**: wrap the integer in a single-element list (`[x]`) and compare as lists.
3. **Both lists**: compare elements pairwise in order, returning the first non-zero result; if all paired elements match, compare list lengths.

## Part 1 (`part1.py`)

Parse each blank-line-separated pair of packets with `json.loads` and evaluate `compare(left, right)`. Sum the 1-based indices of all pairs where `compare(left, right) < 0`.

- **Answer**: `6046`

## Part 2 (`part2.py`)

Collect all non-blank packet lines together with the two divider packets `[[2]]` and `[[6]]`, sort them using `functools.cmp_to_key(compare)`, and multiply the 1-based indices of `[[2]]` and `[[6]]` in the sorted list to obtain the decoder key.

- **Answer**: `21423`
