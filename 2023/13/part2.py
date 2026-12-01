from aocd import get_data


def find_smudged_reflections(grid: list[str]) -> list[int]:
    n = len(grid)
    matches = []
    for r in range(1, n):
        size = min(r, n - r)
        diffs = sum(
            a != b
            for i in range(size)
            for a, b in zip(grid[r - 1 - i], grid[r + i])
        )
        if diffs == 1:
            matches.append(r)
    return matches


def solve(data: str) -> int:
    total = 0
    for block in data.strip().split("\n\n"):
        rows = block.splitlines()
        cols = ["".join(col) for col in zip(*rows)]

        hs = find_smudged_reflections(rows)
        vs = find_smudged_reflections(cols)
        assert len(hs) + len(vs) == 1, f"Expected unique smudged reflection, got hs={hs}, vs={vs}"
        total += 100 * sum(hs) + sum(vs)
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
    assert solve(EXAMPLE) == 400, f"Example failed: {solve(EXAMPLE)}"
    data = get_data(day=13, year=2023)
    print(solve(data))
