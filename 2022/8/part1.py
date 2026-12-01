from aocd import get_data

EXAMPLE = """\
30373
25512
65332
33549
35390
"""


def solve(data: str) -> int:
    grid = [[int(ch) for ch in line] for line in data.strip().splitlines()]
    rows, cols = len(grid), len(grid[0])
    visible = [[False] * cols for _ in range(rows)]

    for r in range(rows):
        max_h = -1
        for c in range(cols):
            if grid[r][c] > max_h:
                visible[r][c] = True
                max_h = grid[r][c]
        max_h = -1
        for c in range(cols - 1, -1, -1):
            if grid[r][c] > max_h:
                visible[r][c] = True
                max_h = grid[r][c]

    for c in range(cols):
        max_h = -1
        for r in range(rows):
            if grid[r][c] > max_h:
                visible[r][c] = True
                max_h = grid[r][c]
        max_h = -1
        for r in range(rows - 1, -1, -1):
            if grid[r][c] > max_h:
                visible[r][c] = True
                max_h = grid[r][c]

    return sum(sum(row) for row in visible)


if __name__ == "__main__":
    assert solve(EXAMPLE) == 21
    data = get_data(day=8, year=2022)
    print(solve(data))
