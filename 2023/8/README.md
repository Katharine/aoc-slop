# Advent of Code 2023 - Day 8: Haunted Wasteland

## Problem Summary

Given a repeating sequence of Left (`L`) / Right (`R`) navigation instructions and a directed graph where each node maps to `(left, right)` neighbors:

- **Part 1**: Starting from `AAA`, count how many steps it takes to reach `ZZZ`.
- **Part 2**: Starting simultaneously from every node ending in `A`, count how many steps it takes until all active paths are simultaneously at nodes ending in `Z`.

## Solutions

### Part 1 ([part1.py](part1.py))

Parse the instruction string and node adjacency map, then simulate walking from `AAA` while cycling through the `L`/`R` instructions with `itertools.cycle` until reaching `ZZZ`.

- **Answer**: `16343`

### Part 2 ([part2.py](part2.py))

Direct simultaneous simulation is too slow because the answer is on the order of $10^{13}$. Instead, each starting node follows a deterministic walk over the finite state space `(node, step % len(instructions))` and therefore enters a cycle:

1. For every node ending in `A`, record the cycle start, cycle length, and all step indices where a `..Z` node is visited.
2. Check any transient steps before all paths enter their cycles, then combine the cyclic congruences $t \equiv z \pmod{\text{cycle\_len}}$ using the generalized Chinese Remainder Theorem to find the smallest valid step $t$.
   - In the puzzle input, each of the 6 starting paths hits a single `..Z` node at a step equal to its cycle length (`21883`, `13019`, `19667`, `16343`, `18559`, `14681`), so this reduces to the LCM of those cycle lengths.

- **Answer**: `15299095336639`
