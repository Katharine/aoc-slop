# 2015 Day 13: Knights of the Dinner Table

## Problem Overview

We are given a list of directional happiness changes for every ordered pair of dinner guests sitting next to each other at a circular table. Because each adjacent pair $(u, v)$ interacts symmetrically in the total score, the combined edge weight between two neighbors is $w(u, v) = h(u, v) + h(v, u)$.

## Part 1

Find the maximum-weight Hamiltonian cycle over all guests around the circular table.

- Since circular rotations produce identical neighbor pairs, we fix one guest as the starting seat and evaluate all $(n - 1)!$ permutations of the remaining guests.
- For the 8 guests in the puzzle input, $7! = 5{,}040$ permutations are evaluated directly in milliseconds.
- **Answer**: `733` (`part1.py`)

## Part 2

Add yourself to the guest list with `0` happiness change to and from every other guest, and recompute the optimal circular seating arrangement.

- Fixing yourself at seat 0 breaks the circular table into an open linear ordering (maximum-weight Hamiltonian path) of the original $n$ guests, since both edges incident to you contribute `0`.
- Evaluating all $8! = 40{,}320$ permutations of the original 8 guests finds the maximum path weight directly.
- **Answer**: `725` (`part2.py`)
