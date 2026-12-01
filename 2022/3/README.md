# 2022 Day 3: Rucksack Reorganization

## Overview

Each line of the input represents the items packed in a single rucksack, where each item type is denoted by a lowercase (`a`–`z`, priorities `1`–`26`) or uppercase (`A`–`Z`, priorities `27`–`52`) letter.

## Part 1 (`part1.py`)

Each rucksack's items are split evenly into two compartments (the first half and second half of the line). Exactly one item type appears in both compartments.

- Split each line at its midpoint and compute the set intersection of the two halves (`set(line[:mid]) & set(line[mid:])`).
- Convert the single common item to its priority and sum across all rucksacks.

**Answer:** `7746`

## Part 2 (`part2.py`)

Elves are grouped into consecutive sets of three lines. Each group shares a unique badge item type present in all three rucksacks.

- Iterate through the input lines in chunks of three and compute the three-way set intersection (`set(a) & set(b) & set(c)`).
- Convert each group's unique badge item to its priority and sum across all groups.

**Answer:** `2604`
