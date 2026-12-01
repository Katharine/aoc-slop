# Advent of Code 2016 - Day 14: One-Time Pad

## Problem Summary

Given a salt string (puzzle input), generate a stream of lowercase hexadecimal MD5 hashes for `f"{salt}{index}"` starting at index `0`. An index produces a valid key if:
1. Its hash contains three identical characters in a row (considering only the **first** such triplet in the hash).
2. At least one of the next `1000` hashes (`index + 1` through `index + 1000`) contains that same character five times in a row.

The goal is to find the index that produces the `64`th valid key.

## Part 1 (`part1.py`)

To avoid recomputing hashes or re-scanning the 1000-element lookahead window for every candidate, we maintain:
- A cache of `(first_triple, quintuple_chars)` for each computed index, where `first_triple` is extracted with `(.)\1\1` and `quintuple_chars` is the set of all characters matching `(.)\1\1\1\1`.
- A `Counter` tracking how many hashes in the sliding window `[i + 1, i + 1000]` contain a five-in-a-row run for each character.

For each index `i` in order, checking whether `i` is a valid key is $O(1)$ (`window_quints[triple] > 0`), and advancing the window updates the counter by removing index `i + 1` and computing/adding index `i + 1001`.

**Answer:** `15035`

## Part 2 (`part2.py`)

Part 2 adds **key stretching**: each hash is re-hashed `2016` additional times (2017 total MD5 applications on the lowercase ASCII hex representation).

The same sliding-window algorithm applies unchanged, but computing tens of thousands of stretched hashes requires tens of millions of MD5 calls. To keep execution fast:
- We use `binascii.hexlify(hashlib.md5(h).digest())` to stay in `bytes` across all `2016` stretching rounds without repeated UTF-8 encoding/decoding.
- We compute batches of stretched hashes in parallel across CPU cores via `concurrent.futures.ProcessPoolExecutor` on demand whenever the sliding window needs more hashes.

**Answer:** `19968`
