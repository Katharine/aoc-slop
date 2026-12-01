# Advent of Code 2019 - Day 6: Universal Orbit Map

## Problem Summary

Each line `A)B` indicates that object `B` directly orbits object `A`. Since every object except the universal Center of Mass (`COM`) orbits exactly one other object, the orbital map forms a rooted tree with `COM` at the root.

## Part 1 (`part1.py`)

We need the total number of direct and indirect orbits across all objects. Each object's orbit count equals its depth from `COM` in the tree.

- Build a parent-to-children adjacency map from the `parent)child` pairs.
- Run a breadth-first search starting at `("COM", 0)` and sum the depth of every visited node.
- **Time complexity:** $O(N)$, where $N$ is the number of objects.
- **Answer:** `249308`

## Part 2 (`part2.py`)

We need the minimum number of orbital transfers between the object `YOU` orbit (`parent["YOU"]`) and the object `SAN` orbits (`parent["SAN"]`). In a tree, the shortest path between two nodes goes through their lowest common ancestor (LCA).

- Build a `child -> parent` map.
- Walk upward from `parent["YOU"]` to `COM`, recording each ancestor's distance from `parent["YOU"]`.
- Walk upward from `parent["SAN"]`, counting steps until encountering the first ancestor in the recorded map (the LCA); the sum of both distances is the minimum number of transfers.
- **Time complexity:** $O(N)$.
- **Answer:** `349`
