# Advent of Code 2016 — Day 21: Scrambled Letters and Hash

## Problem Summary

We are given a sequence of string-scrambling instructions operating on a password of distinct lowercase letters:

- `swap position X with position Y` — swap the characters at indices `X` and `Y`.
- `swap letter X with letter Y` — swap characters `X` and `Y` wherever they appear.
- `rotate left/right X steps` — cyclically shift the string left or right by `X` positions.
- `rotate based on position of letter X` — find the current index `i` of `X` and rotate right by `1 + i + (1 if i >= 4 else 0)`.
- `reverse positions X through Y` — reverse the inclusive slice `[X..Y]`.
- `move position X to position Y` — remove the character at index `X` and re-insert it at index `Y`.

## Part 1 (`part1.py`)

Directly simulate the instructions on a mutable list of characters starting from `abcdefgh`. Each operation maps cleanly to list indexing, slicing, `pop`, and `insert`.

- **Answer**: `bfheacgd`

## Part 2 (`part2.py`)

Unscramble `fbgdceah` by applying the inverse of each instruction in reverse order:

- `swap position`, `swap letter`, and `reverse positions` are self-inverse.
- `rotate left X` and `rotate right X` invert each other.
- `move position X to position Y` is inverted by `move position Y to position X`.
- `rotate based on position of letter X`: for a length-8 string, the forward index mapping `i -> (2*i + 1 + (i >= 4)) mod 8` is a bijection on `{0..7}` (mapping `0..7` to `1, 3, 5, 7, 2, 4, 6, 0`), so each final index uniquely determines the original index `i` and the left-rotation amount needed to undo the step.

Finally, we verify by running the forward `scramble` on the result and confirming it reproduces `fbgdceah`.

- **Answer**: `gcehdbfa`
