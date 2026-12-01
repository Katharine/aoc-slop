# 2017 Day 24: Electromagnetic Moat

## Problem Summary

Each magnetic component is modeled as an undirected edge `(a, b)` connecting port type `a` to port type `b`, with weight `a + b`. A valid bridge is a trail starting at port `0` where each component is used at most once.

- **Part 1**: Find the maximum total strength (sum of `a + b` over all components in the bridge) among all valid bridges.
- **Part 2**: Find the strength of the longest valid bridge (breaking ties by maximum strength).

## Approach

Both parts use a depth-first backtracking search (DFS) over the multigraph of components starting from port `0`:

1. **Adjacency representation**: Non-loop components `a/b` (`a != b`) are stored in an adjacency list keyed by port type along with a unique component index, tracked with a `used` boolean array so duplicate components are handled properly.
2. **Greedy self-loop absorption**: Any self-loop component `p/p` leaves the current port unchanged while adding non-negative strength (`2 * p`) and `+1` to the bridge length. Therefore, whenever the DFS visits a port `p` for the first time along the current path, all self-loops at `p` are immediately taken (and restored on backtrack), pruning unnecessary branching without sacrificing optimality for either part.
3. **Optimization objective**:
   - In `part1.py`, DFS tracks the maximum `strength` encountered across all valid bridges.
   - In `part2.py`, DFS tracks the maximum `(length, strength)` pair encountered across all valid bridges (including self-loop counts in `length`).

## Results

- **Part 1**: `1906`
- **Part 2**: `1824`
