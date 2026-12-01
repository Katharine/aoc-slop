from aocd import get_data

EXAMPLE = """\
30373
25512
65332
33549
35390
"""


def scenic_score(grid: list[list[int]], r: int, c: int) -> int:
    rows, cols = len(grid), len(grid[0])
    h = grid[r][c]
    score = 1
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        dist = 0
        nr, nc = r + dr, c + dc
        while 0 <= nr < rows and 0 <= nc < cols:
            dist += 1
            if grid[nr][nc] >= h:
                break
            nr += dr
            nc += dc
        score *= dist
    return score


def solve(data: str) -> int:
    grid = [[int(ch) for ch in line] for line in data.strip().splitlines()]
    rows, cols = len(grid), len(grid[0])
    return max(
        scenic_score(grid, r, c)
        for r in range(rows)
        for c in range(cols)
    )


if __name__ == "__main__":
    ex_grid = [[int(ch) for ch in line] for line in EXAMPLE.strip().splitlines()]
    assert scenic_score(ex_grid, 1, 2) == 4
    assert scenic_score(ex_grid, 3, 2) == 8
    assert solve(EXAMPLE) == 8
    data = get_data(day=8, year=2022)
    print(solve(data))
