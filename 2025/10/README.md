# Advent of Code 2025 — Day 10: Factory

## Overview

Each line of input describes a factory machine with an indicator light target `[...]`, a set of buttons `(...)` listing which indices each button affects, and a set of target joltage counters `{...}`.

## Part 1 (`part1.py`)

In Part 1, pushing a button toggles (XORs) the listed indicator lights, starting from all lights off. We need the fewest button presses to reach each machine's target light diagram, summed across all machines.

- Each light diagram and button is encoded as an integer bitmask.
- A breadth-first search (BFS) from state `0` using XOR transitions finds the minimum number of button presses to reach the target mask for each machine.

**Answer:** `469`

## Part 2 (`part2.py`)

In Part 2, pushing a button increments each listed joltage counter by `1`, starting from all zeros. We need the minimum total number of non-negative integer button presses so that every counter equals its target joltage value.

- Each machine is formulated as an Integer Linear Program (ILP):
  - Variables: $x_j \in \mathbb{Z}_{\ge 0}$ for the number of presses of button $j$.
  - Constraints: $A x = b$, where $A_{i,j} = 1$ if button $j$ increments counter $i$ and $b_i$ is the target for counter $i$.
  - Objective: minimize $\sum_j x_j$.
- Solved using `scipy.optimize.milp` (HiGHS) with exact integer verification of $A x = b$ on the rounded solution (and cross-checked against Z3).

**Answer:** `19293`
