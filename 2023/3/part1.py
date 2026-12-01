import re
from aocd import get_data

EXAMPLE = """\
467..114..
...*......
..35..633.
......#...
617*......
.....+.58.
..592.....
......755.
...$.*....
.664.598.."""


def solve(data: str) -> int:
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0])

    total = 0
    for r, line in enumerate(grid):
        for m in re.finditer(r"\d+", line):
            c1, c2 = m.start(), m.end()
            is_part = False
            for nr in range(max(0, r - 1), min(rows, r + 2)):
                for nc in range(max(0, c1 - 1), min(cols, c2 + 1)):
                    ch = grid[nr][nc]
                    if ch != "." and not ch.isdigit():
                        is_part = True
                        break
                if is_part:
                    break
            if is_part:
                total += int(m.group())
    return total


if __name__ == "__main__":
    assert solve(EXAMPLE) == 4361, f"Expected 4361, got {solve(EXAMPLE)}"
    data = get_data(day=3, year=2023)
    print(solve(data))
