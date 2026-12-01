from functools import cache
from aocd import get_data


def solve(data: str) -> int:
    grid = [line.strip() for line in data.strip().splitlines() if line.strip()]
    rows = len(grid)
    cols = len(grid[0])

    @cache
    def ways(r: int, c: int) -> int:
        ch = grid[r][c]
        if ch == "9":
            return 1
        nh_ch = str(int(ch) + 1)
        total = 0
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == nh_ch:
                total += ways(nr, nc)
        return total

    return sum(
        ways(r, c)
        for r in range(rows)
        for c in range(cols)
        if grid[r][c] == "0"
    )


if __name__ == "__main__":
    ex1 = """.....0.
..4321.
..5..2.
..6543.
..7..4.
..8765.
..9...."""
    assert solve(ex1) == 3

    ex2 = """..90..9
...1.98
...2..7
6543456
765.987
876....
987...."""
    assert solve(ex2) == 13

    ex3 = """012345
123456
234567
345678
4.6789
56789."""
    assert solve(ex3) == 227

    ex4 = """89010123
78121874
87430965
96549874
45678903
32019012
01329801
10456732"""
    assert solve(ex4) == 81

    data = get_data(day=10, year=2024)
    print(solve(data))
