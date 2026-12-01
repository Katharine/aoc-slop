# Advent of Code 2017 - Day 12: Digital Plumber

## Problem Summary

We are given a list of programs and the bidirectional pipes connecting them in the format:

```
<id> <-> <neighbor1>, <neighbor2>, ...
```

This defines an undirected graph over program IDs.

## Part 1

**Goal:** Determine how many programs are in the connected component containing program ID `0`.

**Approach ([part1.py](part1.py)):**
- Parse each line into an undirected adjacency map (`dict[int, set[int]]`).
- Run a breadth-first search (BFS) starting from node `0`, tracking all visited nodes.
- Return the total number of visited nodes.

**Answer:** `113`

## Part 2

**Goal:** Determine the total number of distinct connected components (groups) in the graph.

**Approach ([part2.py](part2.py)):**
- Parse the input into the same undirected adjacency map.
- Iterate over all nodes; whenever an unvisited node is encountered, increment the group counter and run BFS to mark its entire connected component as visited.
- Return the total group count.

**Answer:** `202`

## Complexity

Both parts run in $O(V + E)$ time and space, where $V$ is the number of programs and $E$ is the number of pipes.
