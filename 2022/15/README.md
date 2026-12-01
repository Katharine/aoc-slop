# Advent of Code 2022 - Day 15: Beacon Exclusion Zone

## Part 1 (`part1.py`)

Each sensor at $(s_x, s_y)$ with closest beacon at $(b_x, b_y)$ defines a Manhattan-distance exclusion diamond of radius $d = |s_x - b_x| + |s_y - b_y|$.

Along a single target row $y = 2\,000\,000$, a sensor excludes the horizontal interval $[s_x - r, s_x + r]$ where $r = d - |s_y - y|$, provided $r \ge 0$. We collect these intervals for all sensors, sort and merge overlapping/adjacent intervals, sum their lengths, and subtract the count of unique known beacons located on row $y$ inside the merged coverage.

- **Answer:** `4560025`

## Part 2 (`part2.py`)

We need the unique uncovered integer point $(x, y) \in [0, 4\,000\,000]^2$.

In rotated coordinates $u = x + y$ and $v = x - y$, each sensor's Manhattan diamond becomes an axis-aligned rectangle:
- $u \in [s_x + s_y - d, s_x + s_y + d]$
- $v \in [s_x - s_y - d, s_x - s_y + d]$

Because the distress beacon is an isolated uncovered point inside the bounding box, at least one of its cardinal neighbors is covered by a sensor (or lies outside the box). Thus the beacon must lie on at least one of the $O(N)$ boundary lines $u = s_x + s_y \pm (d + 1)$, $v = s_x - s_y \pm (d + 1)$, or the box edges $x \in \{0, 4\,000\,000\}$.

For each candidate line, we project every sensor's rectangle onto the line's valid $x$ (or $y$) interval and scan for a gap in $O(N \log N)$ time per line, finding the distress beacon at $(3\,120\,101, 2\,634\,249)$ in milliseconds and computing its tuning frequency $4\,000\,000 x + y$.

- **Answer:** `12480406634249`
