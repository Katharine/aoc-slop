from aocd import get_data


def solve(data: str) -> int:
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0])
    total = 0
    for c in range(cols):
        write_r = 0
        for r in range(rows):
            ch = grid[r][c]
            if ch == "#":
                write_r = r + 1
            elif ch == "O":
                total += rows - write_r
                write_r += 1
    return total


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
    assert solve(example) == 136, f"Expected 136, got {solve(example)}"

    data = get_data(day=14, year=2023)
    print(solve(data))
