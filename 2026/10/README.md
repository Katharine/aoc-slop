# Advent of Code 2026 - Day 10: Icy Expanse

## Problem Summary

Each region in the input is a maze of paths (`.`), impassable crystals (`#`), robots (`@`), and shelters (`S`). Within every region, each robot occupies its own isolated tree-shaped connected component containing one `@` and one `S`. We need the minimum number of instructions for each region to get all robots onto shelters simultaneously, multiplied across all regions.

## Part 1

In Part 1, each instruction moves a single chosen robot by one step. Since every robot lives in an isolated connected component with one shelter, robots cannot interfere with one another, and the minimum instructions for a region is the sum of shortest-path lengths from each `@` to its reachable `S`.

- Implemented in [part1.py](part1.py) using BFS from each robot's starting position.
- Region minima: `64`, `112`, `80`, `128`, `776` (product: `56958648320`).

## Part 2

In Part 2 (broadcast mode), each instruction (`U`, `D`, `L`, `R`) is sent simultaneously to every robot in a region: each robot moves one step in that direction if the target tile is not `#`, and otherwise stays put. A robot already on `S` will move off `S` if an instruction allows it.

- Implemented in [part2.py](part2.py) using A* search over the tuple of robot positions in each region.
- Uses an admissible and consistent heuristic: the maximum of single-robot shortest distances to `S` and (when component sizes are at most 150) exact precomputed 2-robot backward BFS distances across all pairs of robots in the region.
- Region minima: `31`, `25`, `32`, `79`, `542` (product: `1061886400`).
