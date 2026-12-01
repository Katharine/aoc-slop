# Advent of Code 2020 Day 7: Handy Haversacks

## Overview

Each rule defines a directed weighted edge from an outer bag color to the required quantities and colors of bags it directly contains, forming a directed acyclic graph (DAG) of bag containment rules.

## Part 1 (`part1.py`)

We parse each rule with regular expressions and build the **reverse graph** mapping each inner bag color to the outer bag colors that can directly contain it. Starting a breadth-first search (BFS) from `shiny gold`, we collect every reachable ancestor color. The number of distinct visited colors gives the total number of bag colors that can eventually contain at least one `shiny gold` bag.

- **Answer:** `112`

## Part 2 (`part2.py`)

Using the forward containment graph, we recursively compute the total number of individual bags required inside a given color with memoization (`functools.cache`):

$$\text{count\_inside}(c) = \sum_{(k, u) \in \text{rules}[c]} k \cdot \bigl(1 + \text{count\_inside}(u)\bigr)$$

Evaluating `count_inside("shiny gold")` yields the total number of bags required inside a single `shiny gold` bag.

- **Answer:** `6260`
