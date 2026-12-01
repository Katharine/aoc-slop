# 2016 Day 20: Firewall Rules

## Problem Summary

We are given a list of inclusive blocked IP ranges (`lo-hi`) over the 32-bit unsigned integer space `0` through `4294967295`.

- **Part 1**: Find the lowest-valued IP address that is not blocked by any range.
- **Part 2**: Count the total number of IP addresses that are allowed (not blocked by any range).

## Approach

### Part 1 ([part1.py](part1.py))

Sort all blocked intervals by their start value `lo`. Maintain the smallest candidate allowed IP starting at `candidate = 0`. For each sorted interval `(lo, hi)`:

- If `lo > candidate`, then `candidate` falls in a gap before all remaining intervals, so it is the lowest unblocked IP.
- Otherwise (`lo <= candidate`), advance `candidate = max(candidate, hi + 1)`.

Time complexity is $O(n \log n)$ for sorting the $n$ intervals.

**Answer**: `4793564`

### Part 2 ([part2.py](part2.py))

Sort all blocked intervals by `lo`, clamp them to `[0, 4294967295]`, and merge overlapping or adjacent intervals (`lo <= prev_hi + 1`). Sum the lengths `(hi - lo + 1)` of the merged blocked intervals and subtract from the total number of 32-bit IPs (`4294967296`).

Time complexity is $O(n \log n)$.

**Answer**: `146`
