# Advent of Code 2024 - Day 22: Monkey Market

## Overview

Each buyer starts with an initial secret number that evolves via a 24-bit xorshift-like PRNG step:

1. `s = (s ^ (s << 6)) & 0xFFFFFF` (multiply by 64, XOR, mod $2^{24}$)
2. `s = (s ^ (s >> 5)) & 0xFFFFFF` (floor divide by 32, XOR, mod $2^{24}$)
3. `s = (s ^ (s << 11)) & 0xFFFFFF` (multiply by 2048, XOR, mod $2^{24}$)

## Part 1 (`part1.py`)

We vectorize the 2000 PRNG steps across all buyers simultaneously using a NumPy `uint64` array and sum the resulting 2000th secret numbers.

- **Answer**: `17965282217`

## Part 2 (`part2.py`)

Each buyer's price is the ones digit (`s % 10`) of each of their 2001 secret numbers (initial plus 2000 generated), producing 2000 consecutive price changes in `[-9, 9]`.

- Every 4-change window `(d0, d1, d2, d3)` is encoded into a base-19 integer key in `[0, 19^4)` (`130,321` possible sequences) by shifting each delta by `+9`.
- Since the monkey sells on the **first** occurrence of a sequence for each buyer, we use `np.unique(keys[b], return_index=True)` per buyer to locate the first occurrence of every seen sequence and accumulate its corresponding selling price into a flat `totals` array.
- The maximum value in `totals` is the highest achievable banana count.

- **Answer**: `2152`
