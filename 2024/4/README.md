# 2024 Day 4: Ceres Search

## Part 1 (`part1.py`)

Count every occurrence of the word `XMAS` in a 2D letter grid across all 8 directions (horizontal, vertical, and diagonal, both forwards and backwards, with overlapping allowed).

- Iterate through every cell `(r, c)` in the grid containing `X`.
- For each of the 8 direction vectors `(dr, dc)`, check that the endpoint `(r + 3*dr, c + 3*dc)` lies within the grid bounds and that the subsequent three cells spell `M`, `A`, `S`.
- Runs in `O(R * C)` time and `O(1)` extra space.

**Answer:** `2644`

## Part 2 (`part2.py`)

Count every `X-MAS` pattern: two diagonal occurrences of `MAS` (forwards or backwards) intersecting at their shared center `A`.

- Iterate through every interior cell `(r, c)` (`1 <= r < rows - 1`, `1 <= c < cols - 1`) containing `A`.
- Check that both opposite-corner pairs — `(grid[r-1][c-1], grid[r+1][c+1])` and `(grid[r-1][c+1], grid[r+1][c-1])` — are either `('M', 'S')` or `('S', 'M')`.
- Runs in `O(R * C)` time and `O(1)` extra space.

**Answer:** `1952`
