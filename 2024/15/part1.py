from aocd import get_data

DIRS = {
    "^": (-1, 0),
    "v": (1, 0),
    "<": (0, -1),
    ">": (0, 1),
}


def solve(data: str) -> int:
    grid_part, moves_part = data.strip().split("\n\n")
    grid = [list(line) for line in grid_part.splitlines()]
    moves = "".join(moves_part.splitlines())

    rows = len(grid)
    cols = len(grid[0])
    rr = rc = -1
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "@":
                rr, rc = r, c
                grid[r][c] = "."
                break
        if rr != -1:
            break

    for move in moves:
        dr, dc = DIRS[move]
        nr, nc = rr + dr, rc + dc
        if grid[nr][nc] == "#":
            continue
        if grid[nr][nc] == ".":
            rr, rc = nr, nc
            continue
        # grid[nr][nc] == "O"
        er, ec = nr, nc
        while grid[er][ec] == "O":
            er += dr
            ec += dc
        if grid[er][ec] == ".":
            grid[er][ec] = "O"
            grid[nr][nc] = "."
            rr, rc = nr, nc

    total = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "O":
                total += 100 * r + c
    return total


SMALL_EXAMPLE = """########
#..O.O.#
##@.O..#
#...O..#
#.#.O..#
#...O..#
#......#
########

<^^>>>vv<v>>v<<"""

LARGE_EXAMPLE = """##########
#..O..O.O#
#......O.#
#.OO..O.O#
#..O@..O.#
#O#..O...#
#O..O..O.#
#.OO.O.OO#
#....O...#
##########

<vv>^<v^>v>^vv^v>v<>v^v<v<^vv<<<^><<><>>v<vvv<>^v^>^<<<><<v<<<v^vv^v>^
vvv<<^>^v^^><<>>><>^<<><^vv^^<>vvv<>><^^v>^>vv<>v<<<<v<^v>^<^^>>>^<v<v
><>vv>v^v^<>><>>>><^^>vv>v<^^^>>v^v^<^^>v^^>v^<^v>v<>>v^v^<v>v^^<^^vv<
<<v<^>>^^^^>>>v^<>vvv^><v<<<>^^^vv^<vvv>^>v<^^^^v<>^>vvvv><>>v^<<^^^^^
^><^><>>><>^^<<^^v>>><^<v>^<vv>>v>>>^v><>^v><<<<v>>v<v<v>vvv>^<><<>^><
^>><>^v<><^vvv<^^<><v<<<<<><^v<<<><<<^^<v<^^^><^>>^<v^><<<^>>^v<v^v<v^
>^>>^v>vv>^<<^v<>><<><<v<<v><>v<^vv<<<>^^v^>^^>>><<^v>>v^v><^^>>^<>vv^
<><^^>^^^<><vvvvv^v<v<<>^v<v>v<<^><<><<><<<^^<<<^<<>><<><^^^>^^<>^>v<>
^^>vv<^v^v<vv>^<><v<^v>^^^>>>^^vvv^>vvv<>>>^<^>>>>>^<<^v>^vvv<>^<><<v>
v^^>>><<^^<>>^v^<v^vv<>v^<<>^<^v^v><^<<<><<^<v><v<>vv>>v><v^<vv<>v^<<^"""


if __name__ == "__main__":
    assert solve(SMALL_EXAMPLE) == 2028, solve(SMALL_EXAMPLE)
    assert solve(LARGE_EXAMPLE) == 10092, solve(LARGE_EXAMPLE)
    data = get_data(day=15, year=2024)
    print(solve(data))
