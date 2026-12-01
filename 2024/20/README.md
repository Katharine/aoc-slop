# Advent of Code 2024 - Day 20: Race Condition

## Problem Summary

We are given a grid racetrack with walls (`#`), track cells (`.`), a start (`S`), and an end (`E`). Without cheating, a program takes 1 picosecond per orthogonal step along the unique path from `S` to `E`. Once per race, a program may disable collision and pass through walls for up to a fixed number of picoseconds, starting and ending on track cells. Cheats are uniquely identified by their `(start, end)` pair.

- **Part 1**: Count how many cheats lasting at most 2 picoseconds save at least 100 picoseconds.
- **Part 2**: Count how many cheats lasting at most 20 picoseconds save at least 100 picoseconds.

## Approach

1. Run BFS from `S` (`dist_s`) and from `E` (`dist_e`) over non-wall cells to compute the shortest distance from the start and to the end for every reachable track cell, along with the uncheated baseline time `base_time = dist_s[E]`.
2. Since any cheat is uniquely defined by its start track cell `(r, c)` and end track cell `(nr, nc)` within Manhattan distance `d = |r - nr| + |c - nc| <= max_cheat`, the fastest total race time using that cheat is:
   `dist_s[r][c] + d + dist_e[nr][nc]`
   and the time saved is:
   `base_time - (dist_s[r][c] + d + dist_e[nr][nc])`.
3. For each reachable track cell `(r, c)`, iterate over all cells `(nr, nc)` inside the Manhattan diamond of radius `max_cheat` (`2` for Part 1, `20` for Part 2) and count all track destinations saving at least 100 picoseconds.

## Solutions

- [part1.py](part1.py): `1286`
- [part2.py](part2.py): `989316`
