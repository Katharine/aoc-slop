# Advent of Code 2016 - Day 9: Explosives in Cyberspace

## Overview

Given a compressed string containing repeat markers of the form `(LxR)` (repeat the next `L` characters `R` times, ignoring whitespace), compute the length of the decompressed output without materializing it.

## Part 1 (`part1.py`)

In version 1 of the format, markers inside a repeated data section are treated as literal text rather than expanded.

- Strip whitespace and scan left-to-right with index `i`.
- On a literal character, add `1` to the total and advance `i` by `1`.
- On a marker `(LxR)` ending at `j`, add `L * R` to the total and jump `i` directly past the marker's data section (`j + 1 + L`).

**Answer:** `110346`

## Part 2 (`part2.py`)

In version 2 of the format, markers inside a repeated data section are also recursively decompressed, producing a multi-gigabyte output too large to materialize.

- Recursively compute `decompressed_length(s, start, end)` over half-open index ranges `[start, end)`.
- On a literal character, add `1` and advance `i` by `1`.
- On a marker `(LxR)` ending at `j`, assert that `j + 1 + L <= end` (all markers are properly nested), add `decompressed_length(s, j + 1, j + 1 + L) * R`, and advance `i` to `j + 1 + L`.

**Answer:** `10774309173`
