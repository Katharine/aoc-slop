# 2022 Day 22: Monkey Map

## Part 1

We parse the map into a sparse dictionary of `(row, col)` coordinates (1-indexed) for all `.` and `#` tiles, while precomputing the `[min, max]` column bounds for each row and `[min, max]` row bounds for each column (verifying every row and column is contiguous).

Starting at the leftmost open tile `.` in row 1 facing right (`0`), we tokenize the path into step counts and turns (`L`/`R`). On each single step in the current direction:
- If the next tile is off the board, we wrap to the opposite bound of the current row or column.
- If the destination tile is a wall `#`, movement stops immediately for the current instruction (before wrapping if the wall was across the wrap boundary).

Finally, we compute the password `1000 * row + 4 * col + facing`.

- **Answer:** `66292`

## Part 2

Instead of hardcoding face edge transitions for one specific cube net, `part2.py` folds any valid 6-face cube net automatically in 3D:

1. **Identify faces:** With face size $N = \sqrt{|\text{grid}| / 6}$, group tiles into 6 macro-grid faces `(fr, fc)`.
2. **3D Folding (BFS):** Assign the first face an orthonormal basis `(normal, right, down) = ((0,0,1), (1,0,0), (0,-1,0))`, and BFS across adjacent 2D faces, rotating the basis by 90° around the shared edge whenever stepping to a neighbor (`right`: `(r, -n, d)`, `down`: `(d, r, -n)`, `left`: `(-r, n, d)`, `up`: `(-d, r, n)`). Each of the 6 faces maps uniquely to one of the 6 unit axis normals.
3. **3D Edge Wrapping:** Represent each tile `(lr, lc)` on face `(n, r, d)` in doubled integer coordinates on the cube surface:
   $$P = N\vec{n} + (2\,\text{lc} - (N-1))\vec{r} + (2\,\text{lr} - (N-1))\vec{d}$$
   Stepping off the face in 3D direction $\vec{v}$ moves onto the face with outward normal $\vec{n}' = \vec{v}$, new forward direction $\vec{v}' = -\vec{n}$, and new surface coordinate $P' = P + \vec{v} - \vec{n}$. Projecting $P'$ and $\vec{v}'$ onto the target face's `(r', d')` basis yields the exact target `(row, col, facing)`.
4. **Verification:** Before tracing the path, we verify the involution property across every boundary tile and outward facing (stepping across an edge, turning 180°, stepping back, and turning 180° returns to the exact starting tile and facing).

- **Answer:** `127012`
