from collections import deque

from aocd import get_data

DIRS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def solve(data: str) -> int:
    grid = [list(line) for line in data.splitlines()]
    rows = len(grid)
    cols = len(grid[0]) if rows else 0

    deg = [[0] * cols for _ in range(rows)]
    queue = deque()
    removed = [[False] * cols for _ in range(rows)]

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "@":
                continue
            cnt = 0
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "@":
                    cnt += 1
            deg[r][c] = cnt
            if cnt < 4:
                removed[r][c] = True
                queue.append((r, c))

    total_removed = 0
    while queue:
        r, c = queue.popleft()
        total_removed += 1
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "@" and not removed[nr][nc]:
                deg[nr][nc] -= 1
                if deg[nr][nc] < 4:
                    removed[nr][nc] = True
                    queue.append((nr, nc))

    return total_removed


EXAMPLE = """..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@."""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 43, f"Expected 43, got {solve(EXAMPLE)}"
    print(solve(get_data(day=4, year=2025)))
