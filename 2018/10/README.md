# Advent of Code 2018 - Day 10: The Stars Align

## Overview

Each input line defines a point of light with an initial position $(x_i, y_i)$ and constant velocity $(v_{x,i}, v_{y,i})$. At second $t$, each point sits at:

$$(x_i + v_{x,i} t,\; y_i + v_{y,i} t)$$

The points converge briefly to spell a message in ASCII art before drifting apart again.

## Solution

### Finding the Alignment Time

Both the bounding-box width $\max_i x_i(t) - \min_i x_i(t)$ and height $\max_i y_i(t) - \min_i y_i(t)$ are convex functions of $t$ (each is the pointwise maximum of linear functions minus the pointwise minimum of linear functions). Their sum (the half-perimeter) is therefore convex as well, with a global minimum right where the points align into text.

1. Use exponential search starting from $t = 0$ to bracket the minimum where the bounding-box half-perimeter begins increasing.
2. Binary search on the discrete derivative $\text{metric}(t) \le \text{metric}(t+1)$ to locate the minimum in $O(N \log T)$ time.
3. Check a small local window around that $t$ by bounding-box area $(\text{width}+1)(\text{height}+1)$ to ensure the exact tightest frame is selected.

### Part 1 ([part1.py](part1.py))

Render the grid of `#` and `.` characters within the bounding box at the alignment time $t = 10054$ and read the 8 letters spelled out:

```
######.....###..######..######....##......##....#####...######
#...........#........#..#........#..#....#..#...#....#..#.....
#...........#........#..#.......#....#..#....#..#....#..#.....
#...........#.......#...#.......#....#..#....#..#....#..#.....
#####.......#......#....#####...#....#..#....#..#####...#####.
#...........#.....#.....#.......######..######..#.......#.....
#...........#....#......#.......#....#..#....#..#.......#.....
#.......#...#...#.......#.......#....#..#....#..#.......#.....
#.......#...#...#.......#.......#....#..#....#..#.......#.....
######...###....######..######..#....#..#....#..#.......######
```

- **Answer**: `EJZEAAPE`

### Part 2 ([part2.py](part2.py))

Return the exact alignment time $t$ computed by `find_min_time`.

- **Answer**: `10054`
