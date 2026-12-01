# 2023 Day 9: Mirage Maintenance

## Approach

Each line of the input is a sequence of integers representing a value's history. We repeatedly compute sequences of adjacent differences (`b - a`) until all values in the sequence are zero.

### Part 1 (`part1.py`)

To extrapolate the next value of a history, we start with `0` at the end of the all-zero row and work upward, adding the last element of each row to the extrapolated value from the row below. Equivalently, the next value is the sum of the last elements of all non-zero difference rows (including the original sequence).

- **Answer**: `2175229206`

### Part 2 (`part2.py`)

To extrapolate the previous value of a history, we record the first element of each non-zero difference row, start with `0` at the all-zero row, and fold back upward via `val = first - val` (an alternating sum of the leading elements, which is also equivalent to reversing the sequence and extrapolating forward).

- **Answer**: `942`
