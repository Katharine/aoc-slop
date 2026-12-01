from collections import deque
from aocd import get_data


def is_open(x: int, y: int, favorite: int) -> bool:
    if x < 0 or y < 0:
        return False
    val = x * x + 3 * x + 2 * x * y + y + y * y + favorite
    return val.bit_count() % 2 == 0


def solve(favorite: int, target: tuple[int, int] = (31, 39)) -> int:
    start = (1, 1)
    q = deque([(start[0], start[1], 0)])
    visited = {start}
    while q:
        x, y, dist = q.popleft()
        if (x, y) == target:
            return dist
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if (nx, ny) not in visited and is_open(nx, ny, favorite):
                visited.add((nx, ny))
                q.append((nx, ny, dist + 1))
    raise ValueError("Target unreachable")


if __name__ == "__main__":
    # Verify example grid and distance
    expected_grid = [
        ".#.####.##",
        "..#..#...#",
        "#....##...",
        "###.#.###.",
        ".##..#..#.",
        "..##....#.",
        "#...##.###",
    ]
    for y, row in enumerate(expected_grid):
        actual = "".join("." if is_open(x, y, 10) else "#" for x in range(len(row)))
        assert actual == row, f"Row {y} mismatch: {actual} != {row}"
    assert solve(10, (7, 4)) == 11

    favorite = int(get_data(day=13, year=2016).strip())
    print(solve(favorite))
