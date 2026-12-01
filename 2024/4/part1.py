from aocd import get_data

DIRECTIONS = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1),
]
TARGET = "XMAS"


def solve(data: str) -> int:
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0]) if rows else 0
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "X":
                continue
            for dr, dc in DIRECTIONS:
                end_r = r + 3 * dr
                end_c = c + 3 * dc
                if 0 <= end_r < rows and 0 <= end_c < cols:
                    if (
                        grid[r + dr][c + dc] == "M"
                        and grid[r + 2 * dr][c + 2 * dc] == "A"
                        and grid[end_r][end_c] == "S"
                    ):
                        count += 1
    return count


if __name__ == "__main__":
    example1 = """\
..X...
.SAMX.
.A..A.
XMAS.S
.X...."""
    assert solve(example1) == 4, solve(example1)

    example2 = """\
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
    assert solve(example2) == 18, solve(example2)

    data = get_data(day=4, year=2024)
    print(solve(data))
