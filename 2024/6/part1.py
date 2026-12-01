from aocd import get_data

DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
DIR_MAP = {"^": 0, ">": 1, "v": 2, "<": 3}


def solve(data: str) -> int:
    grid = data.splitlines()
    rows, cols = len(grid), len(grid[0])

    r = c = d = 0
    for i, row in enumerate(grid):
        for j, ch in enumerate(row):
            if ch in DIR_MAP:
                r, c, d = i, j, DIR_MAP[ch]
                break

    visited = {(r, c)}
    while True:
        dr, dc = DIRS[d]
        nr, nc = r + dr, c + dc
        if not (0 <= nr < rows and 0 <= nc < cols):
            break
        if grid[nr][nc] == "#":
            d = (d + 1) % 4
        else:
            r, c = nr, nc
            visited.add((r, c))

    return len(visited)


EXAMPLE = """\
....#.....
.........#
..........
..#.......
.......#..
..........
.#..^.....
........#.
#.........
......#..."""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 41, f"Expected 41, got {solve(EXAMPLE)}"
    data = get_data(day=6, year=2024)
    print(solve(data))
