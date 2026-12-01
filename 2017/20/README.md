# Advent of Code 2017 - Day 20: Particle Swarm

## Problem Overview

We are given 1,000 particles in 3D space, each with initial position `p`, initial velocity `v`, and constant acceleration `a`. At each discrete tick:

1. `v += a`
2. `p += v`

Thus, after `t` ticks (`t >= 0`), each coordinate `c in {x, y, z}` evolves as a closed-form quadratic in `t`:

$$p_c(t) = p_c + v_c t + \frac{a_c}{2} t(t+1) = \frac{a_c}{2} t^2 + \left(v_c + \frac{a_c}{2}\right) t + p_c$$

## Part 1 (`part1.py`)

We want the particle that stays closest to `<0,0,0>` in Manhattan distance as `t -> infinity`.

For each axis `c`, the eventual sign `s_c in {-1, 0, +1}` of `p_c(t)` for sufficiently large `t` is determined by the first nonzero value among `(a_c, v_c, p_c)`. Therefore, for all sufficiently large `t`:

$$2 \cdot D(t) = 2 \sum_c |p_c(t)| = A t^2 + B t + C$$

where:
- $A = \sum_c |a_c|$
- $B = \sum_c s_c (2 v_c + a_c)$
- $C = \sum_c 2 s_c p_c$

The particle that stays closest in the long run is simply the one minimizing the integer tuple `(A, B, C)` lexicographically.

- **Answer:** `119`

## Part 2 (`part2.py`)

Particles that occupy the exact same position on the same tick collide and are simultaneously destroyed so they cannot participate in future collisions. We want the number of particles surviving after all collisions resolve.

Rather than relying on an arbitrary simulation horizon, we solve for all exact collision times analytically:

1. For every pair of particles `(i, j)`, setting $p_{i,c}(t) = p_{j,c}(t)$ yields an integer quadratic (or linear/constant) equation per axis:
   $$(\Delta a_c) t^2 + (2 \Delta v_c + \Delta a_c) t + 2 \Delta p_c = 0$$
2. We find the exact non-negative integer roots `t >= 0` for each axis using integer square roots (`math.isqrt`) and intersect the root sets across `x`, `y`, and `z`.
3. Grouping all candidate colliding pairs by tick `t` and processing ticks in ascending order, at each `t` we mark any particle involved in a pair where both particles are still alive, then remove all particles marked at tick `t` simultaneously.

We also cross-checked the analytical result against a direct 1,000-tick simulation.

- **Answer:** `471`
