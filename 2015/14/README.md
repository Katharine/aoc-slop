# Advent of Code 2015 - Day 14: Reindeer Olympics

## Problem Summary

Each reindeer alternates between flying at a fixed speed `speed` (km/s) for `fly` seconds and resting (0 km/s) for `rest` seconds, starting by flying. The race lasts `2503` seconds.

## Part 1 (`part1.py`)

For a total race duration $T$, each reindeer completes full cycles of length $c = \text{fly} + \text{rest}$, plus a remaining partial cycle of $r = T \bmod c$ seconds. During the partial cycle, the reindeer flies for $\min(r, \text{fly})$ seconds.

Total distance after $T$ seconds is therefore computed directly in $O(1)$ per reindeer:

$$\text{distance} = \left(\lfloor T / c \rfloor \cdot \text{fly} + \min(T \bmod c, \text{fly})\right) \cdot \text{speed}$$

The answer is the maximum distance across all reindeer at $T = 2503$: **2655**.

## Part 2 (`part2.py`)

Under the revised scoring rules, at the end of every second $t \in [1, 2503]$, every reindeer tied for the maximum distance so far earns 1 point.

We simulate the race second-by-second (`t` from `0` to `2502`):
- If `t % (fly + rest) < fly`, add `speed` to that reindeer's cumulative distance.
- Find the current leading distance `max(distances.values())`, and increment the score of every reindeer at that distance.

The answer is the maximum accumulated points at $T = 2503$: **1059**.
