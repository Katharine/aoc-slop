# Advent of Code 2017 — Day 4: High-Entropy Passphrases

## Part 1

A passphrase is a space-separated sequence of lowercase words and is valid if it contains no duplicate words.

In `part1.py`, each non-empty line is split into words and validated by checking `len(words) == len(set(words))`. Counting all valid lines yields **`383`**.

## Part 2

Under the stricter policy, a passphrase is invalid if any two words are anagrams of each other (which also subsumes exact duplicates).

In `part2.py`, each word is canonicalized by sorting its characters into a tuple (`tuple(sorted(w))`), and a line is valid if all canonicalized words are distinct (`len(words) == len(set(words))`). Counting all valid lines yields **`265`**.
