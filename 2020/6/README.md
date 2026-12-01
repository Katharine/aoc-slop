# 2020 Day 6: Custom Customs

## Problem Summary

The input consists of groups of customs declaration answers separated by blank lines (`\n\n`). Within each group, each line lists the questions (`a`–`z`) to which one person answered "yes".

## Solutions

- **Part 1** (`part1.py`): For each group, count the distinct questions answered "yes" by *anyone* in the group (set union across lines, computed by taking `set(group.replace("\n", ""))`), and sum those counts across all groups.
  - Answer: `6590`
- **Part 2** (`part2.py`): For each group, convert each person's line to a `set` and take the set intersection (`set.intersection(*people)`) to count the questions answered "yes" by *everyone* in the group, then sum those counts across all groups.
  - Answer: `3288`
