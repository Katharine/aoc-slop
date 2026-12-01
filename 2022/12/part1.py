from collections import deque
from aocd import get_data

EXAMPLE = """Sabqponm
abcryxxl
accszExk
acctuvwj
abdefghi"""


def solve(data: str) -> int:
    grid = [list(line) for line in data.splitlines() if line]
    rows = len(grid)
    cols = len(grid[0])

    start = end = None
    elev = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            ch = grid[r][c]
            if ch == "S":
                start = (r, c)
                elev[r][c] = 0
            elif ch == "E":
                end = (r, c)
                elev[r][c] = 25
            else:
                elev[r][c] = ord(ch) - ord("a")

    assert start is not None and end is not None

    q = deque([(start[0], start[1], 0)])
    visited = {start}
    while q:
        r, c, d = q.popleft()
        if (r, c) == end:
            return d
        max_h = elev[r][c] + 1
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                if elev[nr][nc] <= max_h:
                    visited.add((nr, nc))
                    q.append((nr, nc, d + 1))

    raise ValueError("No path found")


if __name__ == "__main__":
    assert solve(EXAMPLE) == 31, f"Expected 31, got {solve(EXAMPLE)}"
    data = get_data(day=12, year=2022)
    print(solve(data))
