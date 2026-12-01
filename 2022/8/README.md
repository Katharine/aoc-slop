# Advent of Code 2022 - Day 8: Treetop Tree House

## Overview

Given a 2D grid of tree heights (`0` to `9`), we evaluate visibility from the outside of the grid (Part 1) and scenic viewing scores from inside the grid (Part 2).

## Part 1 (`part1.py`)

A tree is visible from outside the grid if all trees between it and at least one edge along its row or column are strictly shorter than it (all edge trees are automatically visible).

We perform four linear sweeps over the grid in $O(R \cdot C)$ time:
- Left-to-right and right-to-left along each row
- Top-to-bottom and bottom-to-top along each column

During each sweep, we track the running maximum height seen so far (initialized to `-1`). Any tree taller than the running maximum is marked visible and updates the maximum. Finally, we count all marked cells.

**Answer:** `1647`

## Part 2 (`part2.py`)

For each tree, its viewing distance in each of the four cardinal directions is the number of trees visible before reaching either the grid boundary or the first tree of equal or greater height (inclusive of that blocking tree). A tree's scenic score is the product of its four viewing distances.

For every cell `(r, c)`, we walk outward in each of the four directions until hitting the boundary or a tree with height `>= grid[r][c]`, multiply the four distances, and take the maximum over the entire grid.

**Answer:** `392080`
