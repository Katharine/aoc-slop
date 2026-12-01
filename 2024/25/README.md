# Advent of Code 2024 - Day 25: Code Chronicle

## Part 1

Each schematic in the input is a 7×5 grid separated by blank lines:
- **Locks** have a completely filled top row (`#####`) and empty bottom row (`.....`), with pins extending downward.
- **Keys** have an empty top row (`.....`) and filled bottom row (`#####`), with ridges extending upward.

Ignoring the solid top/bottom base rows leaves 5 rows of interior height per column. Each schematic can be converted to a 5-tuple of column heights by counting `#` characters in each column and subtracting `1`.

A lock and a key fit together without overlapping if and only if for every column $c \in \{0, 1, 2, 3, 4\}$:

$$\text{lock}[c] + \text{key}[c] \le 5$$

The solution in [`part1.py`](part1.py) parses all 250 locks and 250 keys and counts all compatible `(lock, key)` pairs.

- **Part 1 Answer:** `3284`

## Part 2

Day 25 is the final puzzle of Advent of Code 2024. With all 49 prior stars collected (including Part 1), Part 2 awards the 50th star automatically upon delivering the chronicle to Santa (claimed via `done`).
