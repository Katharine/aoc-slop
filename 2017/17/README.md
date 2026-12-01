# 2017 Day 17: Spinlock

## Problem Summary

A spinlock starts with a circular buffer `[0]` at position `0`. For each value `v` from `1` to `N`, it advances forward by a fixed step count (the puzzle input, `354`), inserts `v` immediately after that position, and sets the new current position to `v`.

- **Part 1**: Find the value immediately after `2017` once `2017` has been inserted.
- **Part 2**: Find the value immediately after `0` once `50,000,000` has been inserted.

## Approach

### Part 1 ([part1.py](part1.py))

With only 2,017 insertions, directly simulating the circular buffer in a Python list is instantaneous. On each step `v` (when the buffer length is `v`), the insertion index is `pos = (pos + step) % len(buf) + 1`, followed by `buf.insert(pos, v)`. After inserting `2017`, the answer is `buf[(pos + 1) % len(buf)]`.

**Answer:** `2000`

### Part 2 ([part2.py](part2.py))

Because every insertion index `(pos + step) % v + 1` is always in `[1, v]`, the value `0` never moves from index `0`. Therefore, the value immediately after `0` is simply the most recent value `v` inserted at index `1`, and we do not need to store the buffer at all.

Furthermore, whenever `pos + step < v`, no wrap-around occurs: each step increments `pos` by `step + 1` and `v` by `1` (reducing `v - pos` by `step`), and `pos` cannot land on `1`. We can skip `k = (v - pos - 1) // step` non-wrapping steps in O(1) time at once, reducing the runtime from O(N) to O(step * log N) (~6,300 iterations for `N = 50,000,000`).

**Answer:** `10242889`
