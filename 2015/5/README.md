# Advent of Code 2015 - Day 5: Doesn't He Have Intern-Elves For This?

## Part 1

Count how many input strings satisfy all three "nice" properties:

1. At least 3 vowels from `{a, e, i, o, u}`.
2. At least one pair of identical adjacent letters (`s[i] == s[i + 1]`).
3. None of the forbidden substrings `ab`, `cd`, `pq`, or `xy`.

Implemented in `part1.py` with direct linear checks per line (`sum(c in VOWELS for c in s) >= 3`, `zip(s, s[1:])` for adjacent duplicates, and substring membership for forbidden pairs).

**Answer:** `258`

## Part 2

Under the revised rules, count how many input strings satisfy both:

1. A two-letter substring appears at least twice without overlapping: checked by testing whether `s[i:i+2]` occurs in `s[i+2:]` for any valid index `i`.
2. A letter repeats with exactly one letter between the occurrences (`s[i] == s[i + 2]`): checked via `zip(s, s[2:])`.

Implemented in `part2.py`.

**Answer:** `53`
