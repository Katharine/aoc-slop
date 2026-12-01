# Advent of Code 2023 - Day 3: Gear Ratios

## Part 1

Given a 2D engine schematic grid of digits, `.` characters, and symbols, any horizontal number (`\d+`) adjacent (including diagonally) to at least one symbol (any character other than `.` or a digit) is a *part number*.

In [`part1.py`](part1.py), we scan each row with `re.finditer(r"\d+", line)` to locate each number's span `[c1, c2)`. For each match, we inspect its 1-cell-expanded bounding box `[r-1..r+1] x [c1-1..c2]` clamped to the grid bounds. If any cell in that bounding box is a symbol, we add the parsed integer to the total.

- **Answer**: `528819`

## Part 2

A *gear* is any `*` symbol adjacent to *exactly two* part numbers, and its *gear ratio* is the product of those two numbers.

In [`part2.py`](part2.py), we scan every number match in the grid the same way, and for every `*` cell inside its expanded bounding box, we append that number to a list keyed by the `(row, col)` coordinates of the `*`. Using a list per `*` preserves distinct occurrences even when two adjacent numbers share the same value, while each single number match only visits each cell in its bounding box once. Finally, we sum `nums[0] * nums[1]` across all `*` positions with `len(nums) == 2`.

- **Answer**: `80403602`
