# Advent of Code 2020 - Day 19: Monster Messages

## Overview

Given a context-free grammar of numbered rules (single-character terminals and alternations of sub-rule sequences) and a list of received messages, count how many messages completely match rule `0`.

## Part 1

In Part 1 (`part1.py`), the grammar is acyclic (a DAG). For each message, we use top-down memoized matching (`match(rule_id, pos)`) returning the `frozenset` of end indices reachable after matching `rule_id` starting at index `pos`. A message completely matches rule `0` if `len(msg)` is in `match(0, 0)`.

- **Answer**: `118`

## Part 2

In Part 2 (`part2.py`), rules `8` and `11` are replaced with recursive rules:
- `8: 42 | 42 8` (one or more matches of rule `42`)
- `11: 42 31 | 42 11 31` (`k` matches of rule `42` followed by `k` matches of rule `31`, for `k >= 1`)

Because there are no empty (epsilon) productions and neither `8` nor `11` is left-recursive (rule `42` always consumes at least one character before recursing into `8` or `11`), every recursive call strictly advances `pos` up to `len(msg)`. Thus, the same memoized `match(rule_id, pos)` solver terminates cleanly and handles the updated grammar directly.

- **Answer**: `246`
