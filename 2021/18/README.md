# Advent of Code 2021 - Day 18: Snailfish

## Approach

Instead of manipulating nested binary trees with parent pointers, each snailfish number is represented as a flat list of `[value, depth]` pairs in left-to-right leaf order. Because every snailfish number is a full binary tree, this flat representation uniquely encodes the tree structure and simplifies every operation:

- **Addition (`a + b`)**: Concatenate `a` and `b` while incrementing every element's depth by `1`, then reduce.
- **Explode**: Scan left-to-right for the first adjacent pair of elements at `depth >= 5` with equal depth. Add the left value to the preceding element (if any), add the right value to the following element (if any), and replace the two elements with `[0, depth - 1]`.
- **Split**: Scan left-to-right for the first element with `value >= 10` and replace it with `[value // 2, depth + 1]` and `[(value + 1) // 2, depth + 1]`.
- **Reduction**: Repeatedly apply the first eligible explode; if none exists, apply the first eligible split; stop when neither applies.
- **Magnitude**: Evaluate in a single left-to-right pass using a stack of `(value, depth)`. Whenever the top of the stack has the same depth as the current value, pop it and merge `(left, right)` into `(3 * left + 2 * right, depth - 1)` until depths differ.

## Part 1

Parse all snailfish numbers from the input and fold them sequentially from left to right using snailfish addition and reduction, then compute the magnitude of the final sum.

- Solution: `part1.py`
- Answer: `4207`

## Part 2

Snailfish addition is non-commutative, so evaluate `magnitude(add(a, b))` over all ordered pairs of distinct snailfish numbers `(i != j)` and take the maximum.

- Solution: `part2.py`
- Answer: `4635`
