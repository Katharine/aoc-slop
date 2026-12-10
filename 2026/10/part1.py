from collections import deque
from math import prod
from pathlib import Path


def solve_region(region_text: str) -> int:
    grid = region_text.splitlines()
    rows, cols = len(grid), len(grid[0])
    total_steps = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "@":
                dist = {(r, c): 0}
                q = deque([(r, c)])
                found = None
                while q:
                    cr, cc = q.popleft()
                    if grid[cr][cc] == "S":
                        found = dist[(cr, cc)]
                        break
                    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                        nr, nc = cr + dr, cc + dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in dist:
                            dist[(nr, nc)] = dist[(cr, cc)] + 1
                            q.append((nr, nc))
                assert found is not None, f"No shelter reachable from {(r, c)}"
                total_steps += found
    return total_steps


def solve(text: str) -> int:
    regions = [r for r in text.strip().split("\n\n") if r.strip()]
    return prod(solve_region(region) for region in regions)


if __name__ == "__main__":
    example = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""
    assert solve(example) == 48384

    from aocd import get_data

    data = get_data(day=10, year=2026)
    print(solve(data))
