# Advent of Code 2018 — Day 2: Inventory Management System

## Part 1

For each box ID, count character frequencies using `collections.Counter`. Increment `twos` if any character appears exactly `2` times in the ID, and independently increment `threes` if any character appears exactly `3` times (each ID contributes at most 1 to each counter). The checksum is `twos * threes`.

- **Solution**: [`part1.py`](part1.py)
- **Answer**: `5928`

## Part 2

Iterate over all pairs of box IDs (`itertools.combinations`) and find the pair whose Hamming distance is exactly `1` (differing at a single character index). Return the common characters by slicing out that differing index from either ID.

- **Solution**: [`part2.py`](part2.py)
- **Answer**: `bqlporuexkwzyabnmgjqctvfs`
