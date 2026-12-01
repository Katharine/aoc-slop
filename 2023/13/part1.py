from aocd import get_data


def find_horizontal_reflection(grid: list[str]) -> int:
    n = len(grid)
    for r in range(1, n):
        size = min(r, n - r)
        if all(grid[r - 1 - i] == grid[r + i] for i in range(size)):
            return r
    return 0


def solve(data: str) -> int:
    total = 0
    for block in data.strip().split("\n\n"):
        rows = block.splitlines()
        cols = ["".join(col) for col in zip(*rows)]

        h = find_horizontal_reflection(rows)
        v = find_horizontal_reflection(cols)
        assert (h > 0) ^ (v > 0), f"Expected unique reflection, got h={h}, v={v}"
        total += 100 * h + v
    return total


EXAMPLE = """\
#.##..##.
..#.##.#.
##......#
##......#
..#.##.#.
..##..##.
#.#.##.#.

#...##..#
#....#..#
..##..###
#####.##.
#####.##.
..##..###
#....#..#
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 405, f"Example failed: {solve(EXAMPLE)}"
    data = get_data(day=13, year=2023)
    print(solve(data))
