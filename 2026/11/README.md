# Day 11: Sprawling Warehouse

## Part 1

The logistics software operates on a single integer accumulator `acc`, initialized to `2026`, executing 185 instructions sequentially from top to bottom. Each instruction is either:
- `acc = acc + X`
- `acc = X - acc`

with an optional guard `if acc < Y` or `if acc > Y`.

[`part1.py`](part1.py) parses each instruction with a regular expression and simulates the program directly, returning the final `acc` value (`13059428`).

## Part 2

In Part 2, the program actually maps a location ID (any integer, positive or negative) to an item number, and we need to count all integer inputs `z` such that the program outputs `2026`.

Because every instruction is an affine bijection (`z -> z + X` or `z -> X - z`) gated by a threshold comparison (`z < Y` or `z > Y`), the preimage of any closed integer interval `[a, b]` under a single instruction is the union of at most two closed integer intervals (one from the `False` branch where the instruction is skipped, and one from the `True` branch where the inverse affine transform is applied and intersected with the condition).

[`part2.py`](part2.py) starts from the target interval `[(2026, 2026)]` and propagates the set of valid closed intervals backward through the instructions in reverse order, sorting and merging overlapping or adjacent intervals after each step. Summing `hi - lo + 1` over the final disjoint intervals yields `142216182003510`.
