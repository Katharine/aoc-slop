from collections import deque
from aocd import get_data

DIRS = {
    "^": (-1, 0),
    "v": (1, 0),
    "<": (0, -1),
    ">": (0, 1),
}

EXPAND = {
    "#": "##",
    "O": "[]",
    ".": "..",
    "@": "@.",
}


def simulate(data: str) -> tuple[list[list[str]], int, int]:
    grid_part, moves_part = data.strip().split("\n\n")
    grid = [list("".join(EXPAND[ch] for ch in line)) for line in grid_part.splitlines()]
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
        cell = grid[nr][nc]
        if cell == "#":
            continue
        if cell == ".":
            rr, rc = nr, nc
            continue

        start_box = (nr, nc) if cell == "[" else (nr, nc - 1)
        visited = {start_box}
        queue = deque([start_box])
        blocked = False

        while queue:
            br, bc = queue.popleft()
            for tr, tc in ((br + dr, bc + dc), (br + dr, bc + 1 + dc)):
                tcell = grid[tr][tc]
                if tcell == "#":
                    blocked = True
                    break
                if tcell == "[":
                    nb = (tr, tc)
                    if nb not in visited:
                        visited.add(nb)
                        queue.append(nb)
                elif tcell == "]":
                    nb = (tr, tc - 1)
                    if nb not in visited:
                        visited.add(nb)
                        queue.append(nb)
            if blocked:
                break

        if not blocked:
            for br, bc in visited:
                grid[br][bc] = "."
                grid[br][bc + 1] = "."
            for br, bc in visited:
                grid[br + dr][bc + dc] = "["
                grid[br + dr][bc + dc + 1] = "]"
            rr, rc = nr, nc

    return grid, rr, rc


def solve(data: str) -> int:
    grid, _, _ = simulate(data)
    total = 0
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "[":
                total += 100 * r + c
    return total


SMALL_PART2_EXAMPLE = """#######
#...#.#
#.....#
#..OO@#
#..O..#
#.....#
#######

<vv<<^^<<^^"""

SMALL_PART2_EXPECTED = """##############
##...[].##..##
##...@.[]...##
##....[]....##
##..........##
##..........##
##############"""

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

LARGE_PART2_EXPECTED = """####################
##[].......[].[][]##
##[]...........[].##
##[]........[][][]##
##[]......[]....[]##
##..##......[]....##
##..[]............##
##..@......[].[][]##
##......[][]..[]..##
####################"""


def render(grid: list[list[str]], rr: int, rc: int) -> str:
    lines = [row.copy() for row in grid]
    lines[rr][rc] = "@"
    return "\n".join("".join(row) for row in lines)


if __name__ == "__main__":
    g_small, rr_s, rc_s = simulate(SMALL_PART2_EXAMPLE)
    assert render(g_small, rr_s, rc_s) == SMALL_PART2_EXPECTED, render(g_small, rr_s, rc_s)

    g_large, rr_l, rc_l = simulate(LARGE_EXAMPLE)
    assert render(g_large, rr_l, rc_l) == LARGE_PART2_EXPECTED, render(g_large, rr_l, rc_l)
    assert solve(LARGE_EXAMPLE) == 9021, solve(LARGE_EXAMPLE)

    data = get_data(day=15, year=2024)
    print(solve(data))
