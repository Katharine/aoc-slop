# Advent of Code 2021 — Day 1: Sonar Sweep

## Part 1

Given a sequence of depth measurements, count how many measurements are strictly greater than the immediately preceding measurement.

We parse the input into a list of integers `depths` and compare each adjacent pair `(depths[i], depths[i + 1])` using `zip(depths, depths[1:])`, counting where `b > a`.

- Solution: [`part1.py`](part1.py)
- Answer: `1233`

## Part 2

Instead of individual measurements, compare consecutive sums of three-measurement sliding windows:

$$(d_i + d_{i+1} + d_{i+2}) < (d_{i+1} + d_{i+2} + d_{i+3})$$

Since the middle two elements ($d_{i+1}$ and $d_{i+2}$) cancel out on both sides, this simplifies directly to checking whether $d_{i+3} > d_i$. We count these pairs with `zip(depths, depths[3:])`.

- Solution: [`part2.py`](part2.py)
- Answer: `1275`
