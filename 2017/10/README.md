# 2017 Day 10: Knot Hash

## Part 1

Start with the circular list `[0, 1, ..., 255]`, `pos = 0`, and `skip = 0`. For each comma-separated integer `length` in the input:

1. Reverse the circular sublist of `length` elements starting at `pos` by swapping pairs `(pos + i) % 256` and `(pos + length - 1 - i) % 256` for `0 <= i < length // 2`.
2. Advance `pos = (pos + length + skip) % 256`.
3. Increment `skip` by `1`.

After processing all lengths once, multiply the first two numbers in the list (`nums[0] * nums[1]`).

- **Answer:** `7888`
- **Solution:** [part1.py](part1.py)

## Part 2

Compute the full Knot Hash of the trimmed input string:

1. Convert each character of the stripped input to its ASCII byte value and append the fixed suffix `[17, 31, 73, 47, 23]`.
2. Run 64 rounds of the Part 1 twist loop, preserving `pos` and `skip` across rounds, to obtain the 256-element sparse hash.
3. Reduce each consecutive block of 16 elements in the sparse hash via bitwise XOR to produce the 16-element dense hash.
4. Format each dense hash byte as two lowercase hexadecimal digits (`:02x`) and concatenate into a 32-character hex string.

- **Answer:** `decdf7d377879877173b7f2fb131cf1b`
- **Solution:** [part2.py](part2.py)
