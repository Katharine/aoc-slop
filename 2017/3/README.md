# Advent of Code 2017 - Day 3: Spiral Memory

## Part 1 (`part1.py`)

Squares are laid out in concentric rings around square `1` at `(0, 0)`. Ring `k` (`k >= 1`) spans the values from `(2k - 1)^2 + 1` to `(2k + 1)^2`, with each of its four sides having length `2k`:

1. Determine the ring index in $O(1)$ time using integer square root:
   $$k = \left\lfloor \frac{\lfloor\sqrt{n - 1}\rfloor + 1}{2} \right\rfloor$$
2. Compute the 1-based offset along ring `k`: `offset = n - (2k - 1)^2`.
3. Each side has length `2k`, with its midpoint at `offset % (2k) == k` (Manhattan distance `k`) and corners at `offset % (2k) == 0` (Manhattan distance `2k`). Therefore the Manhattan distance is:
   $$k + |( \text{offset} \bmod 2k ) - k|$$

For puzzle input `289326`, the answer is **`419`**.

## Part 2 (`part2.py`)

We simulate the spiral traversal starting at `(0, 0)` with value `1`, moving right, up, left, down with step lengths `1, 1, 2, 2, 3, 3, ...`. At each newly visited coordinate `(x, y)`, we store the sum of all 8 adjacent grid cells already populated, and return the first value strictly greater than the puzzle input.

Because the spiral sums grow exponentially with the number of rings, the simulation reaches the target in fewer than 100 steps.

For puzzle input `289326`, the answer is **`295229`**.
