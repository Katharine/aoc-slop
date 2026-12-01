from collections import deque
from itertools import permutations
from aocd import get_data


def solve(data: str) -> int:
    grid = data.splitlines()
    rows, cols = len(grid), len(grid[0])

    points: dict[str, tuple[int, int]] = {}
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch.isdigit():
                points[ch] = (r, c)

    def bfs(start: tuple[int, int]) -> dict[str, int]:
        sr, sc = start
        q = deque([(sr, sc, 0)])
        seen = {(sr, sc)}
        dists: dict[str, int] = {}
        while q:
            r, c, d = q.popleft()
            ch = grid[r][c]
            if ch.isdigit():
                dists[ch] = d
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    q.append((nr, nc, d + 1))
        return dists

    dist = {p: bfs(pos) for p, pos in points.items()}
    others = [p for p in sorted(points) if p != "0"]

    best = float("inf")
    for order in permutations(others):
        total = dist["0"][order[0]]
        for a, b in zip(order, order[1:]):
            total += dist[a][b]
        total += dist[order[-1]]["0"]
        if total < best:
            best = total
    return int(best)


if __name__ == "__main__":
    example = """\
###########
#0.1.....2#
#.#######.#
#4.......3#
###########"""
    assert solve(example) == 20, solve(example)

    data = get_data(day=24, year=2016)
    print(solve(data))
