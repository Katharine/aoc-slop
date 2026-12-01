from collections import deque
from aocd import get_data

EXAMPLE = """\
...........
.....###.#.
.###.##..#.
..#.#...#..
....#.#....
.##..S####.
.##..#...#.
.......##..
.##.#.####.
.##..##.##.
..........."""


def solve(data: str, steps: int = 64) -> int:
    grid = data.splitlines()
    h, w = len(grid), len(grid[0])
    start = None
    for r, row in enumerate(grid):
        c = row.find("S")
        if c != -1:
            start = (r, c)
            break
    assert start is not None

    dist = {start: 0}
    q = deque([start])
    while q:
        r, c = q.popleft()
        d = dist[(r, c)]
        if d == steps:
            continue
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w and grid[nr][nc] != "#" and (nr, nc) not in dist:
                dist[(nr, nc)] = d + 1
                q.append((nr, nc))

    parity = steps % 2
    return sum(1 for d in dist.values() if d <= steps and d % 2 == parity)


if __name__ == "__main__":
    assert solve(EXAMPLE, 1) == 2
    assert solve(EXAMPLE, 2) == 4
    assert solve(EXAMPLE, 3) == 6
    assert solve(EXAMPLE, 6) == 16

    data = get_data(day=21, year=2023)
    print(solve(data, 64))
