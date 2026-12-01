# Advent of Code 2025 — Day 3: Lobby

Each line of the input represents a bank of batteries labeled with single-digit joltage ratings (`1`–`9`). Turning on a subset of batteries produces a joltage equal to the number formed by concatenating their digits in original order.

## Part 1 (`part1.py`)

We must turn on **exactly 2** batteries per bank to maximize the resulting 2-digit number and sum the maxima across all banks.

Scanning each bank left to right in $O(n)$ time, we track the largest digit seen so far (`max_left`). For each subsequent digit `d`, the best 2-digit number ending at `d` is `10 * max_left + d`. Taking the maximum over all positions gives the optimal joltage for the bank.

- **Answer:** `17359`

## Part 2 (`part2.py`)

Now we must turn on **exactly 12** batteries per bank to form the largest possible 12-digit subsequence, and sum across all banks.

Finding the lexicographically (and numerically) largest length-$k$ subsequence of a length-$n$ string is equivalent to greedily removing `to_drop = n - k` digits using a monotonic decreasing stack:

1. Iterate through the digits of the bank.
2. While `to_drop > 0`, the stack is non-empty, and the top of the stack is smaller than the current digit, pop from the stack and decrement `to_drop`.
3. Push the current digit onto the stack.
4. Take the first `k` digits from the stack (`stack[:k]`).

This runs in $O(n)$ time per bank and generalizes Part 1 (`k = 2`) to `k = 12`.

- **Answer:** `172787336861064`
