# Advent of Code 2024 - Day 23: LAN Party

## Overview

The input describes an undirected graph of computers connected over a local network, with each line `a-b` specifying an undirected edge between computers `a` and `b`.

## Part 1

We need to count all unordered sets of three mutually connected computers (triangles / 3-cliques) where at least one computer's name starts with `t`.

### Approach (`part1.py`)

1. Build an adjacency set `adj[u]` for every computer `u`.
2. Iterate over every node `a` whose name starts with `t`.
3. For each neighbor `b` in `adj[a]`, every common neighbor `c` in `adj[a] & adj[b]` forms a triangle `{a, b, c}`.
4. Deduplicate triangles by inserting `tuple(sorted((a, b, c)))` into a `set`, then return its size.

**Answer:** `1240`

## Part 2

We need to find the largest set of mutually connected computers (the maximum clique in the graph) and format their names sorted alphabetically and joined by commas.

### Approach (`part2.py`)

1. Build the same adjacency sets `adj[u]`.
2. Run the **Bron–Kerbosch algorithm with pivoting** and a branch-and-bound size prune (`len(r) + len(p) <= len(best)`) to find the maximum clique.
   - At each step, choose a pivot `u` from `P | X` maximizing `len(adj[u] & P)` to minimize branching, then recurse on vertices `v` in `P - adj[u]`.
3. Sort the vertices of the largest clique found and join them with commas.

**Answer:** `am,aq,by,ge,gf,ie,mr,mt,rw,sn,te,yi,zb`
