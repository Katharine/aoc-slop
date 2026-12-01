import re
from aocd import get_data

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]


def solve(data: str) -> int:
    map_part, path_part = data.split("\n\n")
    grid: dict[tuple[int, int], str] = {}
    row_bounds: dict[int, tuple[int, int]] = {}
    col_bounds: dict[int, tuple[int, int]] = {}

    for r, line in enumerate(map_part.splitlines(), start=1):
        for c, ch in enumerate(line, start=1):
            if ch in ".#":
                grid[(r, c)] = ch
                if r not in row_bounds:
                    row_bounds[r] = (c, c)
                else:
                    lo, hi = row_bounds[r]
                    row_bounds[r] = (min(lo, c), max(hi, c))
                if c not in col_bounds:
                    col_bounds[c] = (r, r)
                else:
                    lo, hi = col_bounds[c]
                    col_bounds[c] = (min(lo, r), max(hi, r))

    # Sanity check contiguity of every row and column
    for r, (lo, hi) in row_bounds.items():
        for c in range(lo, hi + 1):
            assert (r, c) in grid, f"Gap in row {r} at col {c}"
    for c, (lo, hi) in col_bounds.items():
        for r in range(lo, hi + 1):
            assert (r, c) in grid, f"Gap in col {c} at row {r}"

    # Start at leftmost open tile of row 1
    r = 1
    c = min(col for (row, col), ch in grid.items() if row == 1 and ch == ".")
    facing = 0

    tokens = re.findall(r"\d+|[LR]", path_part.strip())
    for tok in tokens:
        if tok == "R":
            facing = (facing + 1) % 4
        elif tok == "L":
            facing = (facing - 1) % 4
        else:
            steps = int(tok)
            dr, dc = DIRS[facing]
            for _ in range(steps):
                nr, nc = r + dr, c + dc
                if (nr, nc) not in grid:
                    if facing == 0:
                        nc = row_bounds[r][0]
                    elif facing == 2:
                        nc = row_bounds[r][1]
                    elif facing == 1:
                        nr = col_bounds[c][0]
                    else:
                        nr = col_bounds[c][1]
                if grid[(nr, nc)] == "#":
                    break
                r, c = nr, nc

    return 1000 * r + 4 * c + facing


if __name__ == "__main__":
    example = """        ...#
        .#..
        #...
        ....
...#.......#
........#...
..#....#....
..........#.
        ...#....
        .....#..
        .#......
        ......#.

10R5L5R10L4R5L5"""
    assert solve(example) == 6032, f"Expected 6032, got {solve(example)}"

    data = get_data(day=22, year=2022)
    print(solve(data))
