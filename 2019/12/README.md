# Advent of Code 2019 - Day 12: The N-Body Problem

## Part 1

Four moons move in 3D space with integer coordinates and velocities starting at `(0, 0, 0)`. Each time step consists of:

1. **Gravity**: For every unordered pair of moons and each axis (`x`, `y`, `z`), adjust velocities by `+1` / `-1` toward each other (no change if coordinates are equal).
2. **Velocity**: Add each moon's velocity vector to its position vector.

After simulating `1000` steps directly in `part1.py`, we compute each moon's total energy as the product of its potential energy (`|x| + |y| + |z|`) and kinetic energy (`|vx| + |vy| + |vz|`), and sum across all four moons.

- **Answer**: `6423`

## Part 2

Finding the first step where the entire 3D state repeats directly would take far too many steps to brute-force. Two properties of the system make it fast:

1. **Axis independence**: Gravity and velocity updates on the `x`, `y`, and `z` axes never interact with one another, so the 3D simulation decomposes into three independent 1D simulations.
2. **Reversibility**: Each step is a bijection on `(positions, velocities)`—given the current state, the previous position is `pos - vel`, which uniquely determines the gravity applied and therefore the previous velocity. Consequently, the very first repeated state must be the initial state (step `0`).

In `part2.py`, we simulate each 1D axis independently until its positions return to the initial values with all velocities back at `0`, yielding periods `T_x`, `T_y`, and `T_z`. The overall repeat period is `lcm(T_x, T_y, T_z)`.

- **Answer**: `327636285682704`
