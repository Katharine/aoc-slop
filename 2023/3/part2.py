from collections import defaultdict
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

    stars: dict[tuple[int, int], list[int]] = defaultdict(list)
    for r, line in enumerate(grid):
        for m in re.finditer(r"\d+", line):
            val = int(m.group())
            c1, c2 = m.start(), m.end()
            for nr in range(max(0, r - 1), min(rows, r + 2)):
                for nc in range(max(0, c1 - 1), min(cols, c2 + 1)):
                    if grid[nr][nc] == "*":
                        stars[(nr, nc)].append(val)

    return sum(nums[0] * nums[1] for nums in stars.values() if len(nums) == 2)


if __name__ == "__main__":
    assert solve(EXAMPLE) == 467835, f"Expected 467835, got {solve(EXAMPLE)}"
    data = get_data(day=3, year=2023)
    print(solve(data))
