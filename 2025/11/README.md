# 2025 Day 11: Reactor

## Problem Summary

We are given a directed graph of devices (`device: out1 out2 ...`) representing one-way data connections between a server rack and a reactor.

- **Part 1**: Count the total number of distinct directed paths from `you` to `out`.
- **Part 2**: Count the total number of distinct directed paths from `svr` to `out` that visit both `dac` and `fft` (in any order).

## Solution Approach

### Part 1 ([`part1.py`](part1.py))

The subgraph reachable from `you` is a directed acyclic graph (DAG), verified via DFS cycle detection. Using memoized recursion (`functools.lru_cache`), the number of paths from any node `u` to `out` is:

- `1` if `u == "out"`,
- otherwise the sum of path counts from each neighbor `v` of `u`.

This runs in $O(V + E)$ time.

- **Answer**: `590`

### Part 2 ([`part2.py`](part2.py))

The subgraph reachable from `svr` is likewise a DAG. We extend the memoized DP state to `(node, seen_dac, seen_fft)`, updating the boolean flags when visiting `dac` or `fft`, and returning `1` at `out` if and only if both flags are `True`.

As an independent cross-check, because the graph is acyclic, any valid path visits either `dac` then `fft` or `fft` then `dac` (mutually exclusively), so the count also equals:

$$\text{ways}(\text{svr} \to \text{dac}) \cdot \text{ways}(\text{dac} \to \text{fft}) \cdot \text{ways}(\text{fft} \to \text{out}) + \text{ways}(\text{svr} \to \text{fft}) \cdot \text{ways}(\text{fft} \to \text{dac}) \cdot \text{ways}(\text{dac} \to \text{out})$$

Both formulations run in $O(V + E)$ time and produce the exact same result.

- **Answer**: `319473830844560`
