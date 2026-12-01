# 2016 Day 16: Dragon Checksum

## Problem Summary

Starting from a binary initial state, expand the data using a modified dragon curve (`a -> a + "0" + invert(reverse(a))`) until it reaches or exceeds the target disk length, then truncate to the exact disk length. Compute the checksum by repeatedly pairing adjacent bits (`1` if equal, `0` if different) until the resulting string has an odd length.

## Part 1 (`part1.py`)

For disk length `272`, direct simulation of both the dragon curve expansion (using `str.translate` and slicing) and the iterative pairwise checksum reduction runs instantaneously.

- **Answer**: `10010101010011101`

## Part 2 (`part2.py`)

For disk length `35651584` ($17 \times 2^{21}$), we avoid building intermediate checksum strings by using a parity invariant:

- One pairwise reduction maps `(x, y)` to `1 ^ x ^ y` (XNOR).
- By induction, reducing any block of $2^k$ bits ($k \ge 1$) to a single bit yields `1` if and only if the number of `1` bits in the block is even (`0` otherwise).

Extracting the largest power of two dividing the disk length (`chunk_size = n & -n`, which is $2^{21}$ here), each of the 17 output checksum bits is simply computed from `data.count("1", i, i + chunk_size) % 2 == 0`. Combined with C-accelerated string slicing and translation for the ~35.6 MB expansion, Part 2 finishes in a fraction of a second.

- **Answer**: `01100111101101111`
