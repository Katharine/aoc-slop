# 2016 Day 11: Radioisotope Thermoelectric Generators

## Problem Summary

We need to move all radioactive generators (RTGs) and their corresponding microchips across four floors to the fourth floor using an elevator that holds 1 or 2 items and moves one floor per step. A state is invalid if any microchip is on a floor with a generator of a different element without its own generator present.

## Solution Approach

### State Representation & Symmetry Reduction

Because all element pairs are completely interchangeable under the puzzle rules, two states are equivalent if the elevator is on the same floor and the multiset of `(generator_floor, microchip_floor)` pairs is identical. Representing each state canonically as `(elevator_floor, tuple(sorted(pairs)))` dramatically collapses the search space without sacrificing optimality.

We also prune downward moves whenever all floors strictly below the elevator are empty, since moving items back into an empty lower region cannot help reach the fourth floor faster.

### Part 1 ([part1.py](part1.py))

- Parses generator and microchip locations per floor using regular expressions.
- Runs breadth-first search (BFS) over canonical states until all items reach floor 4 (index 3).
- Answer: **31**

### Part 2 ([part2.py](part2.py))

- Adds two additional `(0, 0)` pairs on the first floor (elerium and dilithium generators and microchips).
- Runs A\* search over the canonical state graph using the admissible and consistent heuristic `ceil(sum((3 - g) + (3 - c)) / 2)` (each step can move at most two items one floor closer to floor 4).
- Answer: **55**
