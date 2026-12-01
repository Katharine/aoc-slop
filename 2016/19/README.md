# Advent of Code 2016 - Day 19: An Elephant Named Joseph

## Problem Summary

$N$ Elves (puzzle input: `3018458`) sit in a circle numbered `1` to `N` and take turns stealing all presents from another Elf, removing any Elf who runs out of presents until only one remains.

## Part 1 (`part1.py`)

Each Elf steals from the Elf immediately to their left. This is the classic Josephus problem with step size $k = 2$.

Writing $N = 2^m + \ell$ where $2^m$ is the largest power of $2$ not exceeding $N$ ($0 \le \ell < 2^m$), after $\ell$ eliminations there are $2^m$ Elves remaining and the current Elf (who wins every power-of-two subproblem by symmetry) is at position:

$$J(N) = 2\ell + 1 = 2(N - 2^m) + 1$$

This runs in $O(1)$ time (using `N.bit_length()`) and is cross-checked against a `deque` simulation for $N = 1 \dots 50$.

- **Answer:** `1842613`

## Part 2 (`part2.py`)

Each Elf instead steals from the Elf directly across the circle (index $\lfloor m / 2 \rfloor$ clockwise from the current Elf when $m$ Elves remain).

Tracking the surviving position reveals a power-of-3 recurrence. Let $p = 3^k$ be the largest power of $3$ with $p \le N$:

- If $N = p$: the winner is $N$.
- If $p < N \le 2p$: the winner is $N - p$.
- If $2p < N < 3p$: the winner is $2N - 3p$.

This runs in $O(\log_3 N)$ time and is cross-checked against both a direct $O(N^2)$ list simulation for $N = 1 \dots 99$ and an $O(N)$ two-deque simulation (splitting the circle into the first $\lfloor m / 2 \rfloor$ Elves and the remaining Elves so the Elf across is always at the head of the second deque) on the full puzzle input.

- **Answer:** `1424135`
