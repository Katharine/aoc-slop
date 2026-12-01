# Advent of Code 2017 - Day 11: Hex Ed

## Coordinate System

We model the flat-topped hexagonal grid using **cube coordinates** $(x, y, z)$ satisfying the invariant $x + y + z = 0$. Each of the six cardinal/intercardinal hex directions maps to a unit step that preserves this invariant:

| Direction | $(\Delta x, \Delta y, \Delta z)$ |
|-----------|----------------------------------|
| `n`       | $(0, +1, -1)$                    |
| `s`       | $(0, -1, +1)$                    |
| `ne`      | $(+1, 0, -1)$                    |
| `sw`      | $(-1, 0, +1)$                    |
| `se`      | $(+1, -1, 0)$                    |
| `nw`      | $(-1, +1, 0)$                    |

In cube coordinates, the shortest hex-grid distance from the origin $(0, 0, 0)$ to $(x, y, z)$ is:

$$\max(|x|, |y|, |z|) = \frac{|x| + |y| + |z|}{2}$$

## Part 1 (`part1.py`)

Walk the comma-separated path from $(0, 0, 0)$ by summing the direction vectors for every step, and return `max(abs(x), abs(y), abs(z))` at the final position.

- **Answer**: `707`

## Part 2 (`part2.py`)

Using the same cube-coordinate walk, evaluate the distance from the origin after every step and track the running maximum distance reached at any point along the path.

- **Answer**: `1490`
