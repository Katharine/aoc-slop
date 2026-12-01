# 2019 Day 24: Planet of Discord

## Part 1

The 5×5 bug grid can be represented directly as a 25-bit integer bitmask where bit `r * 5 + c` is set if and only if cell `(r, c)` contains a bug (`#`). Because each tile's biodiversity points equal $2^{5r + c}$, the bitmask integer itself is the layout's biodiversity rating.

In [`part1.py`](part1.py), we simulate the cellular automaton minute-by-minute (a bug survives only with 1 adjacent bug; an empty tile becomes infested with 1 or 2 adjacent bugs), tracking visited bitmasks in a `set` until the first repeated layout is encountered.

- **Answer**: `23967691`

## Part 2

In Part 2, the center tile `(2, 2)` of each depth `d` opens into a nested 5×5 grid at depth `d + 1`, and the outer edges of depth `d` border the four tiles around the center of depth `d - 1`.

In [`part2.py`](part2.py), we precompute the exact `(delta_depth, nr, nc)` adjacency list for all 24 non-center tiles (and verify symmetry) and represent the active bugs sparsely as a `set` of `(depth, r, c)` coordinates. Each minute, we count adjacent bugs for every neighbor of an active bug using `collections.Counter` (cells with zero adjacent bugs can never be populated in the next minute) and apply the survival/infestation rule for 200 minutes.

- **Answer**: `2003`
