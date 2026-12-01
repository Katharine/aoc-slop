from collections import deque
from aocd import get_data


def is_open(x: int, y: int, favorite: int) -> bool:
    if x < 0 or y < 0:
        return False
    val = x * x + 3 * x + 2 * x * y + y + y * y + favorite
    return val.bit_count() % 2 == 0


def solve(favorite: int, max_steps: int = 50) -> int:
    start = (1, 1)
    assert is_open(start[0], start[1], favorite)
    q = deque([(start[0], start[1], 0)])
    visited = {start}
    while q:
        x, y, dist = q.popleft()
        if dist == max_steps:
            continue
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if (nx, ny) not in visited and is_open(nx, ny, favorite):
                visited.add((nx, ny))
                q.append((nx, ny, dist + 1))
    return len(visited)


if __name__ == "__main__":
    assert solve(10, 0) == 1
    assert solve(10, 1) == 3
    assert solve(10, 2) == 5
    assert solve(10, 3) == 6

    favorite = int(get_data(day=13, year=2016).strip())
    print(solve(favorite, 50))
