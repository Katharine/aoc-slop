# 2026 Day 8: Word Pass

## Problem Summary

We are given a seed string `S` of length $L$, a 1-indexed `Password start`, and a `Password length`. Starting from `S`, step $n$ ($n = 1, 2, \dots$) takes the $n$ characters starting at the $n$-th character (0-indexed slice `[n - 1 : 2*n - 1]`) and appends their reverse to the end of the string.

- **Part 1**: Extract `Password length` characters starting at `Password start`.
- **Part 2**: Add `100000000000000` ($10^{14}$) to `Password start` and extract the password.

## Approach

### Part 1 (`part1.py`)

With `Password start = 1267` and `Password length = 16`, the required prefix length is only $1282$. Direct simulation by extending a list of characters takes ~50 steps and runs instantaneously.

### Part 2 (`part2.py`)

Simulating up to index $10^{14}$ is infeasible, so we invert the extension mapping directly for each target index:

1. Let $L = |S|$ and consider 0-indexed position $i \ge L$.
2. Step $n$ appends $n$ characters covering offsets $[n(n-1)/2,\; n(n+1)/2)$ past $L$. Given $\text{offset} = i - L$, the step index $n$ that produced position $i$ is given exactly using integer square root:
   $$n = \left\lfloor \frac{\lfloor\sqrt{8 \cdot \text{offset} + 1}\rfloor + 1}{2} \right\rfloor$$
3. Let $k = \text{offset} - \frac{n(n-1)}{2}$ ($0 \le k < n$). Because step $n$ copies `s[n - 1 : 2*n - 1]` in reverse, character $i$ comes from index:
   $$i' = 2n - 2 - k$$
4. Since $i$ shrinks from $\Theta(n^2)$ to $\Theta(n)$ on every step, repeating this backward jump reaches an index $i < L$ in only a handful of iterations ($O(\log \log i)$ steps per character).

## Answers

- **Part 1**: `sdpbwhcbpghcssbw`
- **Part 2**: `dppcsdpghwbsdpgc`
