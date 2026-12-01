# Advent of Code 2016 — Day 10: Balance Bots

## Problem Summary

A factory of bots passes numbered microchips to other bots or numbered output bins according to two types of instructions:

- `value X goes to bot Y` — initializes bot `Y` with chip `X`.
- `bot B gives low to <dest> and high to <dest>` — once bot `B` holds two chips, it sends the lower-valued chip to its `low` destination and the higher-valued chip to its `high` destination.

## Approach

Both parts share a single queue-based simulation (`simulate` in `part1.py`):

1. Parse all initial chip assignments into a `bots` map and all forwarding rules into a `rules` map.
2. Seed a FIFO queue (`collections.deque`) with every bot that starts with two chips.
3. Repeatedly pop a ready bot, sort its two chips into `(low, high)`, record the comparison `(low, high) -> bot`, and forward each chip to its target bot or output bin. Whenever a receiving bot reaches two chips, enqueue it.

Because each instruction line is parsed once and each bot fires at most once per pair of chips it receives, the simulation runs in $O(N)$ time where $N$ is the number of instructions.

- **Part 1 (`part1.py`)**: Look up which bot performed the comparison `(17, 61)`.
  - Answer: `147`
- **Part 2 (`part2.py`)**: Multiply together the chip values deposited into output bins `0`, `1`, and `2`.
  - Answer: `55637`
