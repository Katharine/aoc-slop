# Advent of Code 2018 - Day 13: Mine Cart Madness

## Problem Summary

We are given a 2D ASCII map of mine cart tracks consisting of straight segments (`|`, `-`), curves (`/`, `\`), intersections (`+`), and carts (`^`, `v`, `<`, `>`). Each tick, carts move one step in row-major `(y, x)` order (top-to-bottom, left-to-right). On curves, carts follow the track; on intersections, each cart cycles through turning **left**, going **straight**, and turning **right**.

## Solution

### Parsing & Kinematics
- Parse the input grid preserving leading whitespace.
- Extract each cart's position `(y, x)`, velocity `(dx, dy)`, and intersection turn counter (`0` = left, `1` = straight, `2` = right), replacing the cart character on the underlying track with `|` (for `^`/`v`) or `-` (for `<`/`>`).
- Update velocity `(dx, dy)` in screen coordinates (`+x` right, `+y` down):
  - Curve `/`: `(dx, dy) -> (-dy, -dx)`
  - Curve `\`: `(dx, dy) -> (dy, dx)`
  - Intersection `+`: left `(dy, -dx)`, straight `(dx, dy)`, right `(-dy, dx)`, then increment turn state modulo 3.

### Part 1 ([part1.py](part1.py))
- Maintain a set of occupied `(y, x)` coordinates.
- At the start of each tick, sort carts by `(y, x)`. Move each cart one step and check immediately whether its new position is already occupied.
- Return the first collision coordinate as `X,Y`.
- **Answer**: `32,8`

### Part 2 ([part2.py](part2.py))
- Maintain a mapping from occupied `(y, x)` coordinates to the active cart at that position, plus an `alive` flag per cart.
- Whenever a cart moves into an occupied square, mark both crashing carts inactive and immediately remove both from the position map so neither moves later in the same tick nor causes further collisions.
- After completing the full tick, filter to remaining alive carts. Stop at the end of the first tick with only one cart left and report its `X,Y` position.
- **Answer**: `38,38`
