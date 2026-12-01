from aocd import get_data

EXAMPLE = """\
2199943210
3987894921
9856789892
8767896789
9899965678"""


def solve(data: str) -> int:
    grid = [[int(ch) for ch in line] for line in data.splitlines() if line]
    rows = len(grid)
    cols = len(grid[0])
    total = 0
    for r in range(rows):
        for c in range(cols):
            val = grid[r][c]
            if all(
                val < grid[nr][nc]
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1))
                if 0 <= nr < rows and 0 <= nc < cols
            ):
                total += val + 1
    return total


if __name__ == "__main__":
    assert solve(EXAMPLE) == 15
    print(solve(get_data(day=9, year=2021)))
