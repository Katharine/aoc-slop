# Advent of Code 2020 - Day 14: Docking Data

## Part 1

Each `mask = ...` instruction defines a 36-bit mask applied to every value written to memory:
- `1` forces the corresponding bit to `1`.
- `0` forces the corresponding bit to `0`.
- `X` leaves the bit unchanged.

We convert each mask into two bitmasks:
- `or_mask`: replace `X` with `0` and parse as binary (sets forced `1` bits).
- `and_mask`: replace `X` with `1` and parse as binary (clears forced `0` bits).

For each `mem[addr] = val` instruction, we store `(val | or_mask) & and_mask` in a dictionary keyed by `addr` and return the sum of all stored values.

- **Answer**: `4886706177792`
- **Solution**: [`part1.py`](part1.py)

## Part 2

Version 2 of the decoder chip leaves values untouched and applies the bitmask to destination memory addresses instead:
- `0` leaves the corresponding address bit unchanged.
- `1` overwrites the address bit with `1`.
- `X` makes the address bit *floating*, taking on both `0` and `1` simultaneously.

For each mask, we precompute:
- `or_mask`: sets all `1`-bit positions in the mask.
- `clear_floating_mask`: clears all `X`-bit positions in the mask to `0`.
- `floating_offsets`: all $2^k$ bit combinations across the $k$ floating `X` positions.

For each `mem[addr] = val` instruction, we compute `base = (addr | or_mask) & clear_floating_mask` and write `val` to `mem[base | offset]` for every `offset` in `floating_offsets`, then sum all values in memory.

- **Answer**: `3348493585827`
- **Solution**: [`part2.py`](part2.py)
