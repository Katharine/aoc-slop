# 2015 Day 1: Not Quite Lisp

## Part 1

Santa starts on floor `0` and moves up one floor for each `(` and down one floor for each `)`. Since addition is commutative, the final floor is simply the number of `(` characters minus the number of `)` characters in the input.

- Implementation: `part1.py`
- Complexity: $O(n)$ time, $O(1)$ extra space
- Answer: `138`

## Part 2

To find the first 1-indexed character position where Santa enters the basement (floor `-1`), we iterate through the input left-to-right while tracking the running floor total, returning the 1-based index immediately upon reaching floor `-1`.

- Implementation: `part2.py`
- Complexity: $O(n)$ time, $O(1)$ extra space
- Answer: `1771`
