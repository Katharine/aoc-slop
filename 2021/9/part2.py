from collections import deque
from math import prod

from aocd import get_data

EXAMPLE = """\
2199943210
3987894921
9856789892
8767896789
9899965678"""


def solve(data: str) -> int:
    grid = [[int(ch) for ch in line] for line in data.splitlines() if line]
    rows = len(grid)
    cols = len(grid[0])

    visited = [[False] * cols for _ in range(rows)]
    basin_sizes: list[int] = []

    for r in range(rows):
        for c in range(cols):
            if visited[r][c] or grid[r][c] == 9:
                continue
            queue = deque([(r, c)])
            visited[r][c] = True
            size = 0
            low_points = 0
            while queue:
                cr, cc = queue.popleft()
                size += 1
                val = grid[cr][cc]
                is_low = True
                for nr, nc in ((cr - 1, cc), (cr + 1, cc), (cr, cc - 1), (cr, cc + 1)):
                    if 0 <= nr < rows and 0 <= nc < cols:
                        if grid[nr][nc] <= val:
                            is_low = False
                        if not visited[nr][nc] and grid[nr][nc] < 9:
                            visited[nr][nc] = True
                            queue.append((nr, nc))
                if is_low:
                    low_points += 1
            assert low_points == 1, f"Component at ({r},{c}) has {low_points} low points"
            basin_sizes.append(size)

    basin_sizes.sort(reverse=True)
    return prod(basin_sizes[:3])


if __name__ == "__main__":
    assert solve(EXAMPLE) == 1134
    print(solve(get_data(day=9, year=2021)))
