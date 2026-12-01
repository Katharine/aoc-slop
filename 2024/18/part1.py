from collections import deque
from aocd import get_data


def solve(data: str, max_coord: int = 70, num_bytes: int = 1024) -> int:
    corrupted = set()
    for line in data.strip().splitlines()[:num_bytes]:
        x, y = map(int, line.split(","))
        corrupted.add((x, y))

    start = (0, 0)
    goal = (max_coord, max_coord)
    queue = deque([(start[0], start[1], 0)])
    visited = {start}

    while queue:
        x, y, dist = queue.popleft()
        if (x, y) == goal:
            return dist
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if (
                0 <= nx <= max_coord
                and 0 <= ny <= max_coord
                and (nx, ny) not in corrupted
                and (nx, ny) not in visited
            ):
                visited.add((nx, ny))
                queue.append((nx, ny, dist + 1))

    raise ValueError("No path found")


EXAMPLE = """\
5,4
4,2
4,5
3,0
2,1
6,3
2,4
1,5
0,6
3,3
2,6
5,1
1,2
5,5
2,5
6,5
1,4
0,4
6,4
1,1
6,1
1,0
0,5
1,6
2,0
"""


if __name__ == "__main__":
    assert solve(EXAMPLE, max_coord=6, num_bytes=12) == 22
    data = get_data(day=18, year=2024)
    print(solve(data))
