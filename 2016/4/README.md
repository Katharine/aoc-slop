# 2016 Day 4: Security Through Obscurity

## Problem Summary

Each input line represents a room with an encrypted name (lowercase letters separated by dashes), a numeric sector ID, and a 5-letter checksum in square brackets (`<name>-<sector_id>[<checksum>]`).

## Part 1 (`part1.py`)

A room is real (not a decoy) when its checksum matches the 5 most frequent letters in its encrypted name (ignoring dashes), sorted by descending frequency and then alphabetically to break ties.

- Parse each line with the regex `^([a-z-]+)-(\d+)\[([a-z]{5})\]$`.
- Count the letters in the name without dashes using `collections.Counter`, sort items by `(-count, letter)`, and compare the top 5 letters against the given checksum.
- Sum the sector IDs of all real rooms.

**Answer:** `409147`

## Part 2 (`part2.py`)

Real room names are encrypted with a Caesar shift cipher where each letter is shifted forward through the alphabet by `sector_id` positions (modulo 26), and dashes become spaces.

- Filter to real rooms using the Part 1 checksum check.
- Decrypt each real room's name with `shift = sector_id % 26`.
- Locate the room whose decrypted name is `northpole object storage` and return its sector ID.

**Answer:** `991`
