from collections import deque
from aocd import get_data


def parse(raw: str) -> list[list[int]]:
    return [[int(ch) for ch in line.strip()] for line in raw.strip().splitlines() if line.strip()]


def step(grid: list[list[int]]) -> int:
    rows = len(grid)
    cols = len(grid[0])
    flashed: set[tuple[int, int]] = set()
    queue: deque[tuple[int, int]] = deque()

    for r in range(rows):
        for c in range(cols):
            grid[r][c] += 1
            if grid[r][c] > 9:
                flashed.add((r, c))
                queue.append((r, c))

    while queue:
        r, c = queue.popleft()
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    grid[nr][nc] += 1
                    if grid[nr][nc] > 9 and (nr, nc) not in flashed:
                        flashed.add((nr, nc))
                        queue.append((nr, nc))

    for r, c in flashed:
        grid[r][c] = 0

    return len(flashed)


def solve(raw: str, steps: int = 100) -> int:
    grid = parse(raw)
    total = 0
    for _ in range(steps):
        total += step(grid)
    return total


if __name__ == "__main__":
    small_example = """
11111
19991
19191
19991
11111
"""
    assert solve(small_example, 1) == 9
    assert solve(small_example, 2) == 9

    example = """
5483143223
2745854711
5264556173
6141336146
6357385478
4167524645
2176841721
6882881134
4846848554
5283751526
"""
    assert solve(example, 10) == 204
    assert solve(example, 100) == 1656

    data = get_data(day=11, year=2021)
    print(solve(data, 100))
