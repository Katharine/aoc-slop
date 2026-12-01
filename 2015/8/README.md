# Advent of Code 2015 - Day 8: Matchsticks

## Part 1

Given a list of double-quoted string literals containing only `\\`, `\"`, and `\xHH` escape sequences, compute the total number of characters of code minus the total number of characters in memory across all lines.

In `part1.py`, `memory_length` strips the surrounding quotes and scans through each literal's inner characters:
- `\\` and `\"` consume 2 code characters for 1 in-memory character.
- `\xHH` (validated as a two-digit hex escape) consumes 4 code characters for 1 in-memory character.
- All other characters consume 1 code character for 1 in-memory character.

Each result is also cross-checked against `len(ast.literal_eval(s))`, and the sum of `len(s) - memory_length(s)` yields **1350**.

## Part 2

Re-encode each original string literal as a new double-quoted string literal (escaping `\` as `\\` and `"` as `\"`, and wrapping in `"..."`), then compute the total encoded length minus the total original code length.

In `part2.py`, `encode` escapes backslashes first, then double quotes, and wraps the result in double quotes (cross-checked against `json.dumps(s)`). Summing `len(encode(s)) - len(s)` over all lines yields **2085**.
