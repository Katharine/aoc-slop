# Advent of Code 2024 - Day 21: Keypad Conundrum

## Problem Summary

We need to type five door codes on a numeric keypad using a chain of robots, each controlled via a directional keypad (`^`, `v`, `<`, `>`, `A`) where pointing a robotic arm over the empty gap causes the robot to panic. All robots begin pointed at `A`.

The complexity of each code is `(shortest length of your input sequence) * (numeric value of the code)`.

- **Part 1**: 2 directional-keypad robots between your directional keypad and the numeric-keypad robot.
- **Part 2**: 25 directional-keypad robots between your directional keypad and the numeric-keypad robot.

## Approach

A key structural property of the chain is that whenever robot $k$ presses a button on its target keypad, every upstream controller ($0 \dots k-1$, where $0$ is you) must have just pressed `A`, and therefore starts and ends each button-press transition aimed at `A`.

This lets us decompose the problem recursively by depth:

- Let `dir_cost(src, dst, depth)` be the minimum number of presses on your keypad needed to move a directional robot at `depth` from `src` to `dst` and press `dst`, with all higher-level controllers starting and ending at `A`.
- **Base case** (`depth == 0`): you press keys directly, so `dir_cost(src, dst, 0) = 1`.
- **Recursive step** (`depth > 0`): run Dijkstra on states `(r, c, ctrl)` representing the robot's current button `(r, c)` (never entering the gap) and its immediate controller's last pressed button `ctrl` (initially `A`). Stepping in direction `d` costs `dir_cost(ctrl, d, depth - 1)` and moves the controller to `d`. Reaching the destination button and pressing it adds `dir_cost(ctrl, 'A', depth - 1)`.
- For the numeric keypad, we run the same Dijkstra search for each consecutive pair of characters in the code (starting from `A`) using `dir_cost(..., num_dir_robots)` as the transition cost.

Memoizing `dir_cost(src, dst, depth)` keeps the total number of subproblems to $5 \times 5 \times D$ ($50$ for Part 1, $625$ for Part 2), solving both parts in milliseconds without assuming any path-ordering heuristics.

## Results

- **Part 1**: `278748` ([part1.py](part1.py))
- **Part 2**: `337744744231414` ([part2.py](part2.py))
