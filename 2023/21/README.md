# 2023 Day 21: Step Counter

## Part 1

Because the garden is a 4-connected grid (a bipartite graph), any garden plot reachable from `S` with shortest-path distance $d$ can be reached in *exactly* $K$ steps if and only if $d \le K$ and $d \equiv K \pmod 2$ (by stepping back and forth along an adjacent plot to consume the remaining even number of steps).

[`part1.py`](part1.py) runs a standard BFS from `S` up to depth `64` and counts all visited cells with even distance.

- **Answer**: `3677`

## Part 2

In Part 2, the map tiles infinitely in all directions and the target step count is $26501365$.

On the $131 \times 131$ puzzle input:
- `S` is at the exact center `(65, 65)`.
- Row `65`, column `65`, and all four outer borders contain no rocks (`#`).
- $26501365 = 202300 \times 131 + 65$.

Because the frontier expands linearly across periodic tiles, the reachable plot count at steps $r + k \cdot P$ (where $P = N$ when the center axes and borders are clear, or $P = 2N$ in general so parity remains constant) grows as an exact quadratic polynomial in $k$ once past any initial transient.

[`part2.py`](part2.py) runs an infinite-grid BFS, samples the reachable count every $P$ steps at residue $r = \text{steps} \bmod P$, waits until consecutive second finite differences are equal, and evaluates the resulting quadratic polynomial at the target $k$ using exact integer arithmetic. This works both for all infinite-grid examples (using $P = 2 \times 11 = 22$) and for the puzzle input (using $P = 131$, where the second difference stabilizes immediately at $29790$).

- **Answer**: `609585229256084`
