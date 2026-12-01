# Advent of Code 2018 — Day 22: Mode Maze

## Overview

Given a cave system `depth` and `target` coordinates `(tx, ty)`, every coordinate `(x, y)` with `x >= 0, y >= 0` has a geologic index, an erosion level `(geologic_index + depth) % 20183`, and a region type `erosion_level % 3`:

- `0`: Rocky
- `1`: Wet
- `2`: Narrow

## Part 1 (`part1.py`)

Compute the erosion levels row by row across the rectangle `0 <= x <= tx`, `0 <= y <= ty` using the recurrence rules (`0` at `(0, 0)` and `(tx, ty)`, `x * 16807` when `y == 0`, `y * 48271` when `x == 0`, and `erosion(x - 1, y) * erosion(x, y - 1)` otherwise). Summing `erosion % 3` over the rectangle gives the total risk level.

- **Answer:** `7299`

## Part 2 (`part2.py`)

Model navigation as shortest-path search over states `(x, y, tool)` using A*:

- Encode tools to match the single region type where each tool is **forbidden**:
  - `0` = neither (forbidden in rocky `0`)
  - `1` = torch (forbidden in wet `1`)
  - `2` = climbing gear (forbidden in narrow `2`)
- With this encoding, a tool is valid in region type `r` iff `tool != r`, and the unique alternative valid tool in region `r` is `3 - r - tool`.
- From `(x, y, tool)`:
  - Switch to `3 - r - tool` in place for cost `7`.
  - Move orthogonally to `(nx, ny)` (`nx >= 0, ny >= 0`) if `region_type(nx, ny) != tool` for cost `1`.
- Start at `(0, 0, TORCH)` and search for `(tx, ty, TORCH)` using the consistent heuristic `|x - tx| + |y - ty| + (7 if tool != TORCH else 0)`.
- The cave erosion/type grid expands dynamically on demand so paths may extend arbitrarily past `tx` or `ty` without relying on fixed padding bounds.

- **Answer:** `1008`
