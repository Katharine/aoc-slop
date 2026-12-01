# 2019 Day 10: Monitoring Station

## Part 1 (`part1.py`)

Each asteroid `#` is parsed into `(x, y)` grid coordinates (with `x` increasing right and `y` increasing down).

From a candidate monitoring station `(x1, y1)`, another asteroid `(x2, y2)` lies along the ray defined by the reduced integer direction vector:

```text
(dx // gcd(dx, dy), dy // gcd(dx, dy))
```

where `dx = x2 - x1` and `dy = y2 - y1`. Exactly one asteroid (the closest one) is directly visible along each distinct ray, so the number of detectable asteroids from `(x1, y1)` is the size of the set of distinct reduced direction vectors to all other asteroids.

Using exact integer `gcd` reduction avoids floating-point precision issues. For the puzzle input, the best monitoring station is at `(31, 20)` with **319** detectable asteroids.

## Part 2 (`part2.py`)

Starting from the optimal station `(31, 20)`, all other asteroids are grouped by their reduced direction vector `(ux, uy)` and sorted within each ray by increasing distance (`gcd(dx, dy)`).

The rays are ordered clockwise starting from straight up `(0, -1)` using an exact rational sort key (`fractions.Fraction`) split into four angular regions:

1. Straight up: `dx == 0, dy < 0`
2. Right half-plane: `dx > 0`, ordered by increasing `dy / dx`
3. Straight down: `dx == 0, dy > 0`
4. Left half-plane: `dx < 0`, ordered by increasing `dy / dx`

Simulating sweeps around the ordered direction queues pops one closest asteroid per ray on each rotation. The 200th vaporized asteroid is `(5, 17)`, yielding `5 * 100 + 17 = 517`.
