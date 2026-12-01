# 2016 Day 18: Like a Rogue

## Problem Summary

Each row of tiles consists of safe tiles (`.`) and traps (`^`). Every tile in the next row is determined by the `left`, `center`, and `right` tiles directly above it in the previous row (treating out-of-bounds wall positions as safe). A tile is a trap in exactly four cases:

- `^^.` (`left` and `center` are traps, `right` is safe)
- `.^^` (`center` and `right` are traps, `left` is safe)
- `^..` (only `left` is a trap)
- `..^` (only `right` is a trap)

## Approach

Representing traps as `1` and safe tiles as `0`, the four trap conditions simplify to:

$$\text{next}[i] = \text{prev}[i - 1] \oplus \text{prev}[i + 1]$$

The `center` tile cancels out completely. Packing the entire row of width $W$ into a single Python integer bitmask allows computing each subsequent row in $O(1)$ bit operations:

```python
row = ((row << 1) ^ (row >> 1)) & mask
```

where `mask = (1 << width) - 1` enforces the safe boundary at both ends. Counting traps per row via `row.bit_count()` lets us compute both parts rapidly:

- **Part 1** (`part1.py`): Simulate 40 rows (including the starting row) and sum safe tiles (`1974`).
- **Part 2** (`part2.py`): Simulate 400,000 rows using the same bitmask loop and subtract total traps from `width * num_rows` (`19991126`).
