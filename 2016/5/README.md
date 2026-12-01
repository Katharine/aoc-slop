# Advent of Code 2016 — Day 5: How About a Nice Game of Chess?

## Problem Summary

Given a Door ID string, generate an 8-character password by hashing `door_id + str(i)` with MD5 for increasing non-negative integers `i = 0, 1, 2, ...` and looking for hashes whose hexadecimal representation begins with five leading zeroes (`00000`).

## Solutions

### Part 1 (`part1.py`)
- Pre-hash the Door ID bytes into a reusable `hashlib.md5` base state and clone it (`base.copy()`) for each integer index `i`.
- Check the raw MD5 digest bytes directly (`d[0] == 0 and d[1] == 0 and d[2] < 16`) instead of hex-encoding every candidate hash.
- When a hash matches, the 6th hexadecimal character is the lower nibble of `d[2]` (`0x0X`), which is appended to the password until 8 characters are collected.
- **Answer**: `f77a0e6e`

### Part 2 (`part2.py`)
- Now the 6th hexadecimal character (`d[2]`) indicates the password position (`0`–`7`) and the 7th hexadecimal character (`d[3] >> 4`) gives the character for that position.
- Positions outside `0`–`7` (`d[2] >= 8`) and positions that have already been filled are ignored; only the first matching hash for each position is kept.
- Because filling all 8 positions requires scanning tens of millions of hashes, `part2.py` parallelizes the search across CPU cores using `multiprocessing.Pool.imap` over ordered chunks of 500,000 indices, processing hits in strictly ascending index order and terminating once all 8 positions are populated.
- **Answer**: `999828ec`
