# Advent of Code 2018 — Day 18: Settlers of The North Pole

## Problem Summary

A 50×50 grid represents a lumber collection area where each acre is either open ground (`.`), trees (`|`), or a lumberyard (`#`). Every minute, all acres update simultaneously based on their 8-connected neighbors:

- Open (`.`) becomes trees (`|`) if at least 3 adjacent acres are trees; otherwise stays open.
- Trees (`|`) becomes a lumberyard (`#`) if at least 3 adjacent acres are lumberyards; otherwise stays trees.
- Lumberyard (`#`) stays a lumberyard if adjacent to at least 1 other lumberyard and at least 1 wooded acre; otherwise becomes open (`.`).

The total resource value is `(number of wooded acres) * (number of lumberyards)`.

## Part 1 (`part1.py`)

Simulate the cellular automaton directly for 10 minutes and compute the resource value of the resulting grid.

- **Answer**: `614812`

## Part 2 (`part2.py`)

Because the 50×50 grid has finitely many states and evolves deterministically, the sequence of grid states must eventually enter a cycle. We record each full grid state in a dictionary mapping state → first-seen minute `start` while storing the resource value at every minute in a history list. As soon as a state repeats at minute `t`, the cycle length is `period = t - start`, and the resource value at minute `1,000,000,000` equals the recorded value at `start + (1_000_000_000 - start) % period`.

- **Answer**: `212176`
