from aocd import get_data

VALID_DIAGONALS = {("M", "S"), ("S", "M")}


def solve(data: str) -> int:
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    count = 0
    for r in range(1, rows - 1):
        for c in range(1, cols - 1):
            if grid[r][c] != "A":
                continue
            diag1 = (grid[r - 1][c - 1], grid[r + 1][c + 1])
            diag2 = (grid[r - 1][c + 1], grid[r + 1][c - 1])
            if diag1 in VALID_DIAGONALS and diag2 in VALID_DIAGONALS:
                count += 1
    return count


if __name__ == "__main__":
    example = """\
MMMSXXMASM
MSAMXMSMSA
AMXSXMAAMM
MSAMASMSMX
XMASAMXAMM
XXAMMXXAMA
SMSMSASXSS
SAXAMASAAA
MAMMMXMMMM
MXMXAXMASX"""
    assert solve(example) == 9, solve(example)

    data = get_data(day=4, year=2024)
    print(solve(data))
