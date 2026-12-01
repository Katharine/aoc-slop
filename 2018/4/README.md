# 2018 Day 4: Repose Record

## Overview

The puzzle input is an unsorted log of overnight guard shifts, fall-asleep events, and wake-up events, with timestamps formatted as `[YYYY-MM-DD HH:MM]`. Because timestamps are fixed-width ISO-like strings, sorting the lines lexicographically restores exact chronological order.

After sorting, we iterate through the events while tracking the active guard and the minute they fell asleep. Each `[sleep_start, wake_minute)` interval increments that guard's 60-element per-minute sleep counter for the midnight hour (`00:00`–`00:59`).

## Part 1 (`part1.py`)

**Strategy 1:** Find the guard with the highest total number of minutes asleep (`sum(counts)`), then find the single minute (`0`–`59`) that guard was asleep the most often. Return `guard_id * best_minute`.

- **Answer:** `77084`

## Part 2 (`part2.py`)

**Strategy 2:** Across every `(guard, minute)` pair, find the pair with the maximum number of times asleep on that exact minute. Return `guard_id * best_minute`.

- **Answer:** `23047`
