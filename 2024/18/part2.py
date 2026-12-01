from collections import deque
from aocd import get_data


def is_reachable(corrupted: set[tuple[int, int]], max_coord: int) -> bool:
    start = (0, 0)
    goal = (max_coord, max_coord)
    if start in corrupted or goal in corrupted:
        return False

    queue = deque([start])
    visited = {start}
    while queue:
        x, y = queue.popleft()
        if (x, y) == goal:
            return True
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if (
                0 <= nx <= max_coord
                and 0 <= ny <= max_coord
                and (nx, ny) not in corrupted
                and (nx, ny) not in visited
            ):
                visited.add((nx, ny))
                queue.append((nx, ny))
    return False


def solve(data: str, max_coord: int = 70) -> str:
    coords = [
        tuple(map(int, line.split(",")))
        for line in data.strip().splitlines()
    ]

    lo, hi = 1, len(coords)
    while lo < hi:
        mid = (lo + hi) // 2
        if is_reachable(set(coords[:mid]), max_coord):
            lo = mid + 1
        else:
            hi = mid

    assert not is_reachable(set(coords[:lo]), max_coord)
    assert is_reachable(set(coords[: lo - 1]), max_coord)
    x, y = coords[lo - 1]
    return f"{x},{y}"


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
    assert solve(EXAMPLE, max_coord=6) == "6,1"
    data = get_data(day=18, year=2024)
    print(solve(data))
