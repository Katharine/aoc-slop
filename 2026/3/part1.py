from pathlib import Path
import sys


def solve(text: str) -> int:
    grid = text.strip().splitlines()
    if not grid:
        return 0
    rows = len(grid)
    cols = len(grid[0])
    row_trees = [[c for c, ch in enumerate(row) if ch == "#"] for row in grid]

    count = 0
    for r, treecols in enumerate(row_trees):
        n = len(treecols)
        for i in range(n):
            c1 = treecols[i]
            for j in range(i + 1, n):
                c2 = treecols[j]
                d = c2 - c1
                r2 = r + d
                if r2 < rows and c2 < cols and grid[r2][c1] == "#" and grid[r2][c2] == "#":
                    count += 1
    return count


def _test() -> None:
    examples = [
        (
            """#...#
.....
.....
.....
#...#""",
            1,
        ),
        (
            """.#..#
.....
.....
.#..#
.....""",
            1,
        ),
        (
            """.....
.....
.##..
.##..
.....""",
            1,
        ),
        (
            """#.###
.##.#
##.##
.#.#.
.##.#""",
            1,
        ),
        (
            """#..#
.##.
.##.
#..#""",
            2,
        ),
        (
            """#...#
.....
..#.#
.....
#.#.#""",
            2,
        ),
        (
            """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
            2,
        ),
        (
            """.##..
.##.#
.....
#.##.
..##.""",
            2,
        ),
        (
            """#.#.#
.....
#.#.#
.....
#.#.#""",
            5,
        ),
        (
            """#####
#####
#####
#####
#####""",
            30,
        ),
    ]
    for idx, (ex, expected) in enumerate(examples, 1):
        got = solve(ex)
        assert got == expected, f"Example {idx}: expected {expected}, got {got}"


if __name__ == "__main__":
    _test()
    if len(sys.argv) > 1:
        data = Path(sys.argv[1]).read_text()
    else:
        from aocd import get_data

        data = get_data(day=3, year=2026)
    print(solve(data))
