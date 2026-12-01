# 2020 Day 23: Crab Cups

## Problem Summary

A circle of numbered cups undergoes repeated moves. On each move:

1. Remove the three cups immediately clockwise of the current cup.
2. Choose the destination cup by decrementing the current cup's label (wrapping around from `1` to the maximum label `n`) until finding a label not among the three picked-up cups.
3. Reinsert the three picked-up cups immediately clockwise of the destination cup in their original order.
4. Advance the current cup to the cup immediately clockwise of it.

- **Part 1** (`part1.py`): Simulate 100 moves on the 9 input cups and return the labels clockwise after cup `1` concatenated as a string (`89372645`).
- **Part 2** (`part2.py`): Extend the circle with sequential cups up to `1,000,000`, simulate `10,000,000` moves, and return the product of the two cup labels immediately clockwise of cup `1` (`21273394210`).

## Approach

Represent the circular singly linked list as a flat 1-indexed array `nxt` where `nxt[c]` holds the label of the cup immediately clockwise of cup `c`.

With this representation, every move runs in $O(1)$ time with no list slicing or searching:

- Pick up `p1 = nxt[cur]`, `p2 = nxt[p1]`, `p3 = nxt[p2]`, and unlink them via `nxt[cur] = nxt[p3]`.
- Decrement `dest` (wrapping to `n`) at most 4 times to skip `{p1, p2, p3}`.
- Splice the three cups after `dest` via `nxt[p3] = nxt[dest]` and `nxt[dest] = p1`.
- Advance `cur = nxt[cur]`.

For Part 2, initializing `nxt = list(range(1, n + 2))` links cups `10..1,000,000` in one step before patching the links for the initial 9 cups and wrapping `nxt[n]` back to the first cup. All `10,000,000` moves complete in a few seconds in Python.
