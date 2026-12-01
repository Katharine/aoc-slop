# 2019 Day 16: Flawed Frequency Transmission

## Part 1

Each phase transforms a length-$N$ list of digits by taking, for 0-based output index $i$ (1-based position $p = i + 1$), the repeating base pattern `[0, 1, 0, -1]` with each element repeated $p$ times and shifted left by 1, then keeping `abs(total) % 10`.

For position $p$, the `+1` segments cover `[i, i + p)` repeating every `4 * p`, and the `-1` segments cover `[i + 2 * p, i + 3 * p)` repeating every `4 * p`. Using a prefix sum array over the current digits, each block sum is computed in $O(1)$, giving $O(N \log N)$ time per phase over 100 phases.

- **Answer**: `84487724`
- **Solution**: [`part1.py`](part1.py)

## Part 2

The real signal repeats the 650-digit input 10,000 times ($N = 6{,}500{,}000$), and the 7-digit message offset (`5975053`) lies well past the midpoint ($N / 2 = 3{,}250{,}000$).

For any index $i \ge N / 2$, the shifted pattern consists solely of `0`s before index $i$ and `1`s from index $i$ through the end of the signal. Therefore, digits in the second half only depend on digits at or after their own position, and each phase simplifies to a reverse cumulative sum modulo 10 over the suffix starting at `offset` (length 524,947):

$$\text{out}[i] = \left(\sum_{j=i}^{N-1} \text{in}[j]\right) \bmod 10$$

Reversing the suffix turns each phase into a single linear-time prefix sum (`itertools.accumulate`) modulo 10. After 100 phases, the last 8 elements of the reversed array (read backwards) give the 8-digit message.

- **Answer**: `84692524`
- **Solution**: [`part2.py`](part2.py)
