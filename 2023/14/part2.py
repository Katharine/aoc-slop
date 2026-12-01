from aocd import get_data


def spin_cycle(grid: list[list[str]]) -> None:
    rows = len(grid)
    cols = len(grid[0])

    # North
    for c in range(cols):
        write = 0
        for r in range(rows):
            ch = grid[r][c]
            if ch == "#":
                write = r + 1
            elif ch == "O":
                if write != r:
                    grid[write][c] = "O"
                    grid[r][c] = "."
                write += 1

    # West
    for r in range(rows):
        row = grid[r]
        write = 0
        for c in range(cols):
            ch = row[c]
            if ch == "#":
                write = c + 1
            elif ch == "O":
                if write != c:
                    row[write] = "O"
                    row[c] = "."
                write += 1

    # South
    for c in range(cols):
        write = rows - 1
        for r in range(rows - 1, -1, -1):
            ch = grid[r][c]
            if ch == "#":
                write = r - 1
            elif ch == "O":
                if write != r:
                    grid[write][c] = "O"
                    grid[r][c] = "."
                write -= 1

    # East
    for r in range(rows):
        row = grid[r]
        write = cols - 1
        for c in range(cols - 1, -1, -1):
            ch = row[c]
            if ch == "#":
                write = c - 1
            elif ch == "O":
                if write != c:
                    row[write] = "O"
                    row[c] = "."
                write -= 1


def north_load(grid: list[list[str]]) -> int:
    rows = len(grid)
    return sum(row.count("O") * (rows - r) for r, row in enumerate(grid))


def grid_key(grid: list[list[str]]) -> str:
    return "\n".join("".join(row) for row in grid)


def solve(data: str, cycles: int = 1_000_000_000) -> int:
    grid = [list(line) for line in data.splitlines()]
    seen: dict[str, int] = {}
    loads: list[int] = []

    for step in range(cycles):
        key = grid_key(grid)
        if key in seen:
            start = seen[key]
            period = step - start
            target = start + (cycles - start) % period
            return loads[target]
        seen[key] = step
        loads.append(north_load(grid))
        spin_cycle(grid)

    return north_load(grid)


if __name__ == "__main__":
    example = """\
O....#....
O.OO#....#
.....##...
OO.#O....O
.O.....O#.
O.#..O.#.#
..O..#O..O
.......O..
#....###..
#OO..#...."""

    after_1 = """\
.....#....
....#...O#
...OO##...
.OO#......
.....OOO#.
.O#...O#.#
....O#....
......OOOO
#...O###..
#..OO#...."""

    after_2 = """\
.....#....
....#...O#
.....##...
..O#......
.....OOO#.
.O#...O#.#
....O#...O
.......OOO
#..OO###..
#.OOO#...O"""

    after_3 = """\
.....#....
....#...O#
.....##...
..O#......
.....OOO#.
.O#...O#.#
....O#...O
.......OOO
#...O###.O
#.OOO#...O"""

    g = [list(line) for line in example.splitlines()]
    spin_cycle(g)
    assert grid_key(g) == after_1
    spin_cycle(g)
    assert grid_key(g) == after_2
    spin_cycle(g)
    assert grid_key(g) == after_3

    assert solve(example) == 64, f"Expected 64, got {solve(example)}"

    data = get_data(day=14, year=2023)
    print(solve(data))
