# Advent of Code 2022 - Day 25: Full of Hot Air

## Overview

Each hot air balloon's fuel requirement is written in **SNAFU** (Special Numeral-Analogue Fuel Units), a balanced base-5 (balanced quinary) numeral system using the digits:

| Digit | Value |
| :---: | :---: |
| `2` | `2` |
| `1` | `1` |
| `0` | `0` |
| `-` | `-1` |
| `=` | `-2` |

## Part 1 (`part1.py`)

We need to sum all SNAFU numbers in the puzzle input and express the total back in SNAFU notation:

1. **SNAFU to decimal (`snafu_to_int`)**: Iterate through the digits left-to-right, accumulating `val = val * 5 + SNAFU_TO_DEC[ch]`.
2. **Decimal to SNAFU (`int_to_snafu`)**: Repeatedly divide `n + 2` by `5`:
   - `n, r = divmod(n + 2, 5)`
   - The current least-significant balanced digit has value `r - 2` (in `{-2, -1, 0, 1, 2}`), mapped back to `=`, `-`, `0`, `1`, `2`.
   - Adding `2` before dividing automatically propagates the carry whenever a standard base-5 remainder is `3` (`-2` with carry `+1`) or `4` (`-1` with carry `+1`).
   - Reverse the collected digits at the end.

- **Answer**: `20==1==12=0111=2--20`

## Part 2

As the final day of Advent of Code 2022, Part 2 requires no additional computation—once Part 1 and all 48 prior stars are completed (49 stars total), submitting Part 2 claims the 50th star and finishes the 2022 calendar.
