# Advent of Code 2018 — Day 7: The Sum of Its Parts

## Problem Summary

We are given a list of directed dependency constraints of the form:

> `Step X must be finished before step Y can begin.`

Each step is a single uppercase letter (`A`–`Z`).

## Part 1 (`part1.py`)

Find the order in which all steps are completed when, among all currently ready steps (those whose prerequisites are all satisfied), we always pick the alphabetically first step.

- **Approach**: Lexicographically smallest topological sort using Kahn's algorithm with a min-heap (`heapq`) of ready steps.
- Initialize the min-heap with all nodes that have no prerequisites.
- Repeatedly pop the smallest ready step, append it to the result, and remove it from each dependent's prerequisite set; whenever a dependent has no remaining prerequisites, push it onto the heap.
- **Answer**: `ACHOQRXSEKUGMYIWDZLNBFTJVP`

## Part 2 (`part2.py`)

Five workers execute steps in parallel. Each step takes `60 + (ord(step) - ord('A') + 1)` seconds (`A=61`, ..., `Z=86`), and when multiple steps are ready, workers still pick them in alphabetical order.

- **Approach**: Event-driven simulation using two min-heaps:
  - `ready`: steps with all prerequisites completed, ordered alphabetically.
  - `in_progress`: `(finish_time, step)` pairs for steps currently being worked on.
- While workers are available and `ready` is non-empty, pop the alphabetically first step and schedule it to finish at `time + duration`.
- Advance `time` to the earliest `finish_time` in `in_progress`, complete *all* steps finishing at that timestamp, and push any newly unlocked dependents into `ready` before assigning new work.
- **Answer**: `985`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2018/7/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2018/7/part2.py
```
