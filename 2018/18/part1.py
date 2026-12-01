from aocd import get_data

EXAMPLE = """.#.#...|#.
.....#|##|
.|..|...#.
..|#.....#
#.#|||#|#|
...#.||...
.|....|...
||...#|.#|
|.||||..|.
...#.|..|."""


def step(grid: list[str]) -> list[str]:
    rows = len(grid)
    cols = len(grid[0])
    nxt = []
    for r in range(rows):
        row_chars = []
        r_lo = max(0, r - 1)
        r_hi = min(rows, r + 2)
        for c in range(cols):
            c_lo = max(0, c - 1)
            c_hi = min(cols, c + 2)
            trees = 0
            lumber = 0
            for nr in range(r_lo, r_hi):
                g_nr = grid[nr]
                for nc in range(c_lo, c_hi):
                    if nr == r and nc == c:
                        continue
                    ch = g_nr[nc]
                    if ch == "|":
                        trees += 1
                    elif ch == "#":
                        lumber += 1
            cur = grid[r][c]
            if cur == ".":
                row_chars.append("|" if trees >= 3 else ".")
            elif cur == "|":
                row_chars.append("#" if lumber >= 3 else "|")
            else:
                row_chars.append("#" if (lumber >= 1 and trees >= 1) else ".")
        nxt.append("".join(row_chars))
    return nxt


def solve(data: str, minutes: int = 10) -> int:
    grid = data.splitlines()
    for _ in range(minutes):
        grid = step(grid)
    trees = sum(row.count("|") for row in grid)
    lumber = sum(row.count("#") for row in grid)
    return trees * lumber


if __name__ == "__main__":
    assert solve(EXAMPLE, 10) == 1147
    data = get_data(day=18, year=2018)
    print(solve(data, 10))
