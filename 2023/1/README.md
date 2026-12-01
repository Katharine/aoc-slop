# Advent of Code 2023 — Day 1: Trebuchet?!

## Part 1

Each line in the calibration document contains ASCII characters including at least one numeric digit. The calibration value for a line is formed by concatenating its first digit and its last digit into a two-digit number.

[part1.py](part1.py) extracts all digit characters from each line, combines the first and last digit (`int(digits[0] + digits[-1])`), and sums the results across all lines.

- **Answer**: `55123`

## Part 2

In Part 2, spelled-out English digits (`one` through `nine`) also count as valid digits. Crucially, spelled-out digits can overlap (for example, `oneight` contains both `one` and `eight`, and `twone` contains `two` and `one`), so naive non-overlapping regex matching or sequential string replacement can miss the true first or last digit.

[part2.py](part2.py) scans each character index `i` from left to right and records a digit whenever `line[i]` is an ASCII digit (`0`–`9`) or `line.startswith(word, i)` matches one of the spelled-out words `one`–`nine`. Because none of these words is a substring of another, index-order scanning captures all overlapping occurrences in the exact order they appear, giving the true first and last digit (`digits[0] * 10 + digits[-1]`).

- **Answer**: `55260`
