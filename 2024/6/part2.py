from aocd import get_data

DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
DIR_MAP = {"^": 0, ">": 1, "v": 2, "<": 3}


def solve(data: str) -> int:
    grid = data.splitlines()
    rows, cols = len(grid), len(grid[0])

    sr = sc = sd = 0
    for i, row in enumerate(grid):
        for j, ch in enumerate(row):
            if ch in DIR_MAP:
                sr, sc, sd = i, j, DIR_MAP[ch]
                break

    # Part 1 path gives all candidate positions for the new obstruction
    r, c, d = sr, sc, sd
    candidates = set()
    while True:
        dr, dc = DIRS[d]
        nr, nc = r + dr, c + dc
        if not (0 <= nr < rows and 0 <= nc < cols):
            break
        if grid[nr][nc] == "#":
            d = (d + 1) % 4
        else:
            r, c = nr, nc
            candidates.add((r, c))
    candidates.discard((sr, sc))

    # Precompute jump tables: stopping coordinate before the next '#' (-1 if exits)
    stop_up = [[-1] * cols for _ in range(rows)]
    for j in range(cols):
        last = -1
        for i in range(rows):
            if grid[i][j] == "#":
                last = i
            elif last != -1:
                stop_up[i][j] = last + 1

    stop_down = [[-1] * cols for _ in range(rows)]
    for j in range(cols):
        last = -1
        for i in range(rows - 1, -1, -1):
            if grid[i][j] == "#":
                last = i
            elif last != -1:
                stop_down[i][j] = last - 1

    stop_left = [[-1] * cols for _ in range(rows)]
    for i in range(rows):
        last = -1
        for j in range(cols):
            if grid[i][j] == "#":
                last = j
            elif last != -1:
                stop_left[i][j] = last + 1

    stop_right = [[-1] * cols for _ in range(rows)]
    for i in range(rows):
        last = -1
        for j in range(cols - 1, -1, -1):
            if grid[i][j] == "#":
                last = j
            elif last != -1:
                stop_right[i][j] = last - 1

    def causes_loop(ob_r: int, ob_c: int) -> bool:
        r, c, d = sr, sc, sd
        seen = set()
        while True:
            state = (r, c, d)
            if state in seen:
                return True
            seen.add(state)

            if d == 0:
                nr = stop_up[r][c]
                if c == ob_c and ob_r < r and (nr == -1 or ob_r >= nr):
                    r = ob_r + 1
                elif nr == -1:
                    return False
                else:
                    r = nr
                d = 1
            elif d == 1:
                nc = stop_right[r][c]
                if r == ob_r and ob_c > c and (nc == -1 or ob_c <= nc):
                    c = ob_c - 1
                elif nc == -1:
                    return False
                else:
                    c = nc
                d = 2
            elif d == 2:
                nr = stop_down[r][c]
                if c == ob_c and ob_r > r and (nr == -1 or ob_r <= nr):
                    r = ob_r - 1
                elif nr == -1:
                    return False
                else:
                    r = nr
                d = 3
            else:
                nc = stop_left[r][c]
                if r == ob_r and ob_c < c and (nc == -1 or ob_c >= nc):
                    c = ob_c + 1
                elif nc == -1:
                    return False
                else:
                    c = nc
                d = 0

    return sum(1 for ob_r, ob_c in candidates if causes_loop(ob_r, ob_c))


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
    assert solve(EXAMPLE) == 6, f"Expected 6, got {solve(EXAMPLE)}"
    data = get_data(day=6, year=2024)
    print(solve(data))
