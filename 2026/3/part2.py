from pathlib import Path
import sys


def solve(text: str) -> int:
    grid = text.strip().splitlines()
    if not grid:
        return 0
    rows = len(grid)
    cols = len(grid[0])

    trees = [(r, c) for r, row in enumerate(grid) for c, ch in enumerate(row) if ch == "#"]
    is_tree = [[ch == "#" for ch in row] for row in grid]

    # Sort trees by column? Iterating over all pairs with r1 >= r0 and c1 > c0
    # Wait: if we sort trees by row (already sorted) and group or just iterate:
    # Even simpler: O(T^2) over T trees, or group by column?
    # Let's check: for each tree P0=(r0, c0), only trees P1=(r1, c1) with r1 >= r0 and c1 > c0
    # and r1 + (c1 - c0) < rows and c0 - (r1 - r0) >= 0 need checking.
    count = 0
    n = len(trees)
    for i in range(n):
        r0, c0 = trees[i]
        for j in range(i + 1, n):
            r1, c1 = trees[j]
            dc = c1 - c0
            if dc <= 0:
                continue
            dr = r1 - r0
            r3 = r1 + dc
            if r3 >= rows:
                # Since trees is sorted by r1, once r1 + 1 >= rows? Wait: dc varies, so can't break on r3 >= rows,
                # only if r1 >= rows which never happens.
                continue
            c2 = c0 - dr
            if c2 < 0:
                continue
            c3 = c1 - dr
            if c3 < 0 or c3 >= cols:
                continue
            r2 = r0 + dc
            if is_tree[r2][c2] and is_tree[r3][c3]:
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
            """.#...
....#
.....
#....
...#.""",
            1,
        ),
        (
            """..#..
.....
#...#
.....
..#..""",
            1,
        ),
        (
            """....#..
.......
#......
.......
......#
.......
..#....""",
            1,
        ),
        (
            """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""",
            6,
        ),
        (
            """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",
            6,
        ),
        (
            """#.###
.##.#
##.##
.#.#.
.##.#""",
            5,
        ),
        (
            """#######
#######
#######
#######
#######
#######
#######""",
            196,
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
