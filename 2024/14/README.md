# Advent of Code 2024 - Day 14: Restroom Redoubt

## Problem Summary

Robots move in straight lines with constant velocities on a wrapping grid of width `101` and height `103` (`x` and `y` wrap modulo `101` and `103`, respectively).

## Part 1 (`part1.py`)

Because robot motion wraps independently along each axis without robot-robot collisions, each robot's position after $t = 100$ seconds is computed in $O(1)$:

$$x' = (x + 100 \cdot v_x) \bmod 101, \qquad y' = (y + 100 \cdot v_y) \bmod 103$$

Excluding robots on the middle vertical line ($x' = 50$) or middle horizontal line ($y' = 51$), we count robots in each of the four quadrants and multiply the four counts together.

- **Answer**: `224969976`

## Part 2 (`part2.py`)

Because the grid dimensions `W = 101` and `H = 103` are coprime (both prime), the $x$-coordinates repeat every `101` seconds and the $y$-coordinates repeat every `103` seconds, giving a full cycle of `101 * 103 = 10403` seconds.

When most robots cluster into the Christmas tree picture, both the horizontal and vertical coordinate distributions tighten dramatically:

1. Find $t_x \in [0, 101)$ minimizing the population variance of the robots' $x$-coordinates (`t_x = 14`).
2. Find $t_y \in [0, 103)$ minimizing the population variance of the robots' $y$-coordinates (`t_y = 64`).
3. Combine the congruences $t \equiv t_x \pmod{101}$ and $t \equiv t_y \pmod{103}$ via the Chinese Remainder Theorem:
   $$t = \left(t_x + \left((t_y - t_x) \cdot 101^{-1} \bmod 103\right) \cdot 101\right) \bmod (101 \cdot 103)$$

This runs in $O((W + H) \cdot N)$ time instead of scanning all $W \cdot H$ frames and yields a visually verified framed Christmas tree at $t = 7892$.

- **Answer**: `7892`
