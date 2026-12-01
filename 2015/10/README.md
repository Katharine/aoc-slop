# 2015 Day 10: Elves Look, Elves Say

## Problem Summary

Starting from a string of digits, repeatedly apply the **look-and-say** transformation: replace each maximal run of identical consecutive digits with `<count><digit>` (for example, `111221` becomes `312211`).

- **Part 1**: Apply the transformation **40** times and find the length of the resulting string.
- **Part 2**: Apply the transformation **50** times and find the length of the resulting string.

## Approach

Each iteration can be computed in linear time $O(N)$ over the current string length using `itertools.groupby`:

```python
def look_and_say(s: str) -> str:
    return "".join(f"{len(list(g))}{k}" for k, g in groupby(s))
```

Although the sequence length grows exponentially by Conway's constant ($\lambda \approx 1.303577$ per step), after 40 steps the string has length ~360k and after 50 steps ~5.1M, so direct simulation in Python completes within a couple of seconds for both parts.

## Results

- **Part 1**: `360154` ([`part1.py`](part1.py))
- **Part 2**: `5103798` ([`part2.py`](part2.py))
