# 2021 Day 10: Syntax Scoring

## Problem Summary

Each line of the navigation subsystem consists of nested chunks bounded by matching delimiter pairs: `()`, `[]`, `{}`, and `<>`. Lines are either **corrupted** (a chunk closes with the wrong delimiter) or **incomplete** (valid so far, but missing closing delimiters at the end).

## Part 1 (`part1.py`)

We parse each line left-to-right using a stack of expected closing characters:

- When encountering an opening delimiter, push its matching closing delimiter onto the stack.
- When encountering a closing delimiter, pop from the stack and verify it matches. If the stack is empty or the popped character differs, the line is corrupted—we add the error score for that first illegal character (`)` = 3, `]` = 57, `}` = 1197, `>` = 25137) to the total and stop scanning the line.

- **Answer**: `290691`

## Part 2 (`part2.py`)

Using the same stack-based scan, we discard any corrupted lines. For each remaining incomplete line, the characters left on the stack in reverse (LIFO) order form the exact completion string needed to close all open chunks.

We score each completion string starting from `0`, multiplying by `5` and adding the character value (`)` = 1, `]` = 2, `}` = 3, `>` = 4) for each closing character in order. Finally, we sort all completion scores and take the middle (median) value.

- **Answer**: `2768166558`

## Complexity

For total input length $N$ across $L$ lines:
- **Part 1**: $O(N)$ time, $O(N)$ worst-case stack space per line.
- **Part 2**: $O(N + L \log L)$ time (linear scan plus sorting the incomplete line scores), $O(N)$ space.
