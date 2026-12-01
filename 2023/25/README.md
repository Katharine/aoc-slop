# Advent of Code 2023 — Day 25: Snowverload

## Part 1

The wiring diagram describes an undirected, unweighted connected graph of components and wires (`1423` vertices, `3171` edges, minimum degree `4`). We need to disconnect exactly **three wires** to split the graph into two disconnected components, then multiply their sizes.

This is a minimum edge cut problem with cut value `3`:

1. Parse the input into an undirected `networkx.Graph` where every edge has unit capacity (`capacity=1`).
2. Fix a starting vertex `s` and order all other vertices `t` by decreasing BFS shortest-path distance from `s`. The farthest vertices from `s` are very likely to lie in the opposite side of the 3-edge cut.
3. Run `networkx.minimum_cut(G, s, t)` (max-flow / min-cut) until a cut of value `3` is found. In practice, the very first candidate `t` immediately finds the cut, splitting the graph into two connected components of sizes `717` and `706`.
4. Multiply the two component sizes: `717 * 706 = 506202`.

Solution: [part1.py](part1.py) — Answer: `506202`

## Part 2

Day 25 is the final puzzle of Advent of Code 2023. With all 49 prior stars collected (including Day 25 Part 1), Part 2 awards the 50th gold star by pushing the big red reset button to restart global snow production (automatically claimed by `aocd` with `"done"`).
