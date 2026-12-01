# Advent of Code 2022 - Day 19: Not Enough Minerals

## Problem Summary

Given a list of robot factory blueprints specifying the ore, clay, and obsidian costs for building four types of robots (ore, clay, obsidian, and geode), start with 1 ore robot and decide which robot (at most one per minute) to build each minute to maximize the number of opened geodes.

- **Part 1**: Compute the sum of quality levels (`blueprint_id * max_geodes`) across all blueprints over 24 minutes.
- **Part 2**: Compute the product of `max_geodes` across only the first 3 blueprints over 32 minutes.

## Approach

Both parts use a branch-and-bound depth-first search (`max_geodes`) that jumps directly to the next robot to construct rather than branching minute-by-minute on wait/build decisions:

1. **Action Jumping**: From any state `(t, ore, clay, obs, r_ore, r_clay, r_obs, geodes)`, choose which robot type to build next, compute the exact wait time `w` until its resource costs are met (using integer ceiling division), and advance by `dt = w + 1` minutes.
2. **Immediate Geode Accounting**: Whenever a geode robot completes with `t_new = t - dt` minutes remaining, immediately add `t_new` to the total geode count rather than tracking geode robot count in the state.
3. **Exact Pruning Bounds**:
   - **Robot production caps**: Since at most one robot can be built per minute, never build more ore robots than the maximum ore cost of any robot, more clay robots than the obsidian robot's clay cost, or more obsidian robots than the geode robot's obsidian cost.
   - **Latest useful build times**: A geode robot must finish with `t_new >= 1`, an obsidian or ore robot with `t_new >= 3`, and a clay robot with `t_new >= 5` to contribute to at least one additional cracked geode.
   - **Optimistic upper bound**: Even if a new geode robot were built every remaining minute, at most `(t - 1) * t // 2` additional geodes can be opened; prune any branch where `geodes + (t - 1) * t // 2 <= best`.

## Results

- **Part 1**: `1192` (~0.05s across all 30 blueprints)
- **Part 2**: `14725` (~0.47s across the first 3 blueprints)

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2022/19/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2022/19/part2.py
```
