from aocd import get_data

from part1 import EXAMPLE, count_energized


def solve(data: str) -> int:
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0])

    starts = (
        [(0, c, 1, 0) for c in range(cols)]
        + [(rows - 1, c, -1, 0) for c in range(cols)]
        + [(r, 0, 0, 1) for r in range(rows)]
        + [(r, cols - 1, 0, -1) for r in range(rows)]
    )
    return max(count_energized(grid, start) for start in starts)


if __name__ == "__main__":
    assert solve(EXAMPLE) == 51, f"Expected 51, got {solve(EXAMPLE)}"
    data = get_data(day=16, year=2023)
    print(solve(data))
