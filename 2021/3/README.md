# 2021 Day 3: Binary Diagnostic

## Overview

Given a diagnostic report consisting of fixed-width binary strings, we decode two submarine metrics from column-wise bit frequencies.

## Part 1 (`part1.py`)

For each bit position across all binary numbers in the report:
- Count the occurrences of `1` and `0`.
- The **gamma rate** uses the most common bit at each position.
- The **epsilon rate** uses the least common bit at each position (the bitwise complement of the gamma rate).

Convert both binary strings to decimal and multiply them to obtain the power consumption (`3309596`).

- **Complexity**: $O(N \cdot W)$ time and $O(W)$ auxiliary space, where $N$ is the number of entries and $W$ is the bit width.

## Part 2 (`part2.py`)

Both ratings are found by iteratively filtering the list of candidate numbers left-to-right by bit position until a single number remains:
- **Oxygen generator rating**: Keep candidates matching the most common bit at the current position, breaking ties in favor of `1`.
- **CO2 scrubber rating**: Keep candidates matching the least common bit at the current position, breaking ties in favor of `0`.

Convert both remaining binary numbers to decimal and multiply them to obtain the life support rating (`2981085`).

- **Complexity**: $O(N \cdot W)$ worst-case time and $O(N)$ auxiliary space.
