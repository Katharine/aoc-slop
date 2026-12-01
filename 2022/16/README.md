# Advent of Code 2022 — Day 16: Proboscidea Volcanium

## Approach

### Graph Compression

Only valves with a positive flow rate (`flow > 0`) are worth opening; zero-flow valves serve only as transit corridors. Using breadth-first search (BFS) from `AA` and each positive-flow valve, we precompute all-pairs shortest distances between the relevant nodes and collapse the tunnel graph into a small complete weighted graph over `AA` and the $n$ useful valves.

### Part 1 (`part1.py`)

Starting at `AA` with `30` minutes remaining, we run a depth-first search over bitmasks of opened valves. Transitioning from the current node `u` to an unopened useful valve `v` takes `dist[u][v] + 1` minutes (travel plus 1 minute to open), contributing `flow[v] * time_left` to the total pressure released. Tracking the maximum pressure across all valid paths yields the answer.

- **Answer:** `1584`

### Part 2 (`part2.py`)

With you and an elephant both starting at `AA` for `26` minutes, the optimal solution partitions the opened valves into two disjoint subsets—one opened by you and one by the elephant.

1. Run the same 26-minute DFS to record `best[mask]`, the maximum pressure a single agent can release while opening the exact subset of valves in `mask`.
2. Apply a Sum-Over-Subsets (SOS) DP pass in $O(n \cdot 2^n)$ time to compute `dp[mask]`, the maximum pressure achievable by opening any subset of `mask`.
3. Evaluate `max(best[mask] + dp[full_mask ^ mask])` over all masks to find the optimal disjoint pair of routes.

- **Answer:** `2052`
