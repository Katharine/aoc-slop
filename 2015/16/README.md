# 2015 Day 16: Aunt Sue

## Problem Summary

We have 500 Aunts Sue, each with a partial list of remembered compound counts (omitted compounds are unknown, not zero). Given the MFCSAM ticker-tape reading for the gift wrapping:

- `children: 3`, `cats: 7`, `samoyeds: 2`, `pomeranians: 3`, `akitas: 0`, `vizslas: 0`, `goldfish: 5`, `trees: 3`, `cars: 2`, `perfumes: 1`

we need to identify which Aunt Sue matches the reading.

## Approach

### Part 1 ([part1.py](part1.py))

Parse each line into `(sue_number, remembered_properties)` and filter for the unique Sue whose remembered properties all exactly equal the corresponding MFCSAM target values (`v == TARGET[k]`).

- **Answer**: `373`

### Part 2 ([part2.py](part2.py))

Update the per-compound matcher to account for the outdated retroencabulator range readings:
- `cats` and `trees`: Sue's value must be strictly greater than the target (`v > TARGET[k]`).
- `pomeranians` and `goldfish`: Sue's value must be strictly fewer than the target (`v < TARGET[k]`).
- All other compounds: exact equality (`v == TARGET[k]`).

Filter for the unique matching Sue.

- **Answer**: `260`
