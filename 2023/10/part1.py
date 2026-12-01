from collections import deque
from aocd import get_data

# Directions: (dr, dc)
N = (-1, 0)
S = (1, 0)
E = (0, 1)
W = (0, -1)

PIPES = {
    "|": (N, S),
    "-": (E, W),
    "L": (N, E),
    "J": (N, W),
    "7": (S, W),
    "F": (S, E),
}


def find_loop(grid: list[str]) -> tuple[tuple[int, int], dict[tuple[int, int], int]]:
    rows = len(grid)
    cols = len(grid[0])

    start = None
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                start = (r, c)
                break
        if start is not None:
            break
    assert start is not None

    sr, sc = start
    start_neighbors = []
    for dr, dc in (N, S, E, W):
        nr, nc = sr + dr, sc + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            ch = grid[nr][nc]
            if ch in PIPES and (-dr, -dc) in PIPES[ch]:
                start_neighbors.append((nr, nc))

    assert len(start_neighbors) == 2, f"Expected 2 neighbors for S, got {start_neighbors}"

    dist = {start: 0}
    q = deque()
    for nb in start_neighbors:
        dist[nb] = 1
        q.append(nb)

    while q:
        r, c = q.popleft()
        d = dist[(r, c)]
        for dr, dc in PIPES[grid[r][c]]:
            nr, nc = r + dr, c + dc
            if (nr, nc) not in dist:
                dist[(nr, nc)] = d + 1
                q.append((nr, nc))

    return start, dist


def solve(data: str) -> int:
    grid = data.splitlines()
    _, dist = find_loop(grid)
    return max(dist.values())


if __name__ == "__main__":
    ex1 = """-L|F7
7S-7|
L|7||
-L-J|
L|-JF"""
    ex2 = """7-F7-
.FJ|7
SJLL7
|F--J
LJ.LJ"""
    assert solve(ex1) == 4, solve(ex1)
    assert solve(ex2) == 8, solve(ex2)

    data = get_data(day=10, year=2023)
    print(solve(data))
