from aocd import get_data

N = (-1, 0)
S = (1, 0)
E = (0, 1)
W = (0, -1)

PIPES = {
    "|": (N, S),
    "-": (E, W),
    "L": (N, E),
    "J": (N, W),
    "7": (S, W),
    "F": (S, E),
}


def trace_loop(grid: list[str]) -> tuple[list[tuple[int, int]], str]:
    rows = len(grid)
    cols = len(grid[0])

    start = None
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                start = (r, c)
                break
        if start is not None:
            break
    assert start is not None

    sr, sc = start
    start_dirs = []
    for dr, dc in (N, S, E, W):
        nr, nc = sr + dr, sc + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            ch = grid[nr][nc]
            if ch in PIPES and (-dr, -dc) in PIPES[ch]:
                start_dirs.append((dr, dc))

    assert len(start_dirs) == 2
    start_dir_set = set(start_dirs)
    start_pipe = next(ch for ch, dirs in PIPES.items() if set(dirs) == start_dir_set)

    # Walk around the loop in order
    loop = [start]
    prev = start
    curr = (sr + start_dirs[0][0], sc + start_dirs[0][1])
    while curr != start:
        loop.append(curr)
        r, c = curr
        for dr, dc in PIPES[grid[r][c]]:
            nxt = (r + dr, c + dc)
            if nxt != prev:
                prev, curr = curr, nxt
                break

    return loop, start_pipe


def solve_picks(data: str) -> int:
    grid = data.splitlines()
    loop, _ = trace_loop(grid)
    n = len(loop)
    twice_area = abs(
        sum(
            loop[i][0] * loop[(i + 1) % n][1] - loop[(i + 1) % n][0] * loop[i][1]
            for i in range(n)
        )
    )
    # Pick's theorem: A = I + B/2 - 1  =>  I = (2A - B) // 2 + 1
    return (twice_area - n) // 2 + 1


def solve_raycast(data: str) -> int:
    grid = data.splitlines()
    loop, start_pipe = trace_loop(grid)
    loop_set = set(loop)
    sr, sc = loop[0]

    enclosed = 0
    for r, row in enumerate(grid):
        inside = False
        for c, ch in enumerate(row):
            if (r, c) in loop_set:
                actual = start_pipe if (r, c) == (sr, sc) else ch
                if actual in ("|", "L", "J"):
                    inside = not inside
            elif inside:
                enclosed += 1
    return enclosed


def solve(data: str) -> int:
    return solve_picks(data)


if __name__ == "__main__":
    ex1 = """...........
.S-------7.
.|F-----7|.
.||.....||.
.||.....||.
.|L-7.F-J|.
.|..|.|..|.
.L--J.L--J.
..........."""

    ex2 = """..........
.S------7.
.|F----7|.
.||OOOO||.
.||OOOO||.
.|L-7F-J|.
.|II||II|.
.L--JL--J.
.........."""

    ex3 = """.F----7F7F7F7F-7....
.|F--7||||||||FJ....
.||.FJ||||||||L7....
FJL7L7LJLJ||LJ.L-7..
L--J.L7...LJS7F-7L7.
....F-J..F7FJ|L7L7L7
....L7.F7||L7|.L7L7|
.....|FJLJ|FJ|F7|.LJ
....FJL-7.||.||||...
....L---J.LJ.LJLJ..."""

    ex4 = """FF7FSF7F7F7F7F7F---7
L|LJ||||||||||||F--J
FL-7LJLJ||||||LJL-77
F--JF--7||LJLJ7F7FJ-
L---JF-JLJ.||-FJLJJ7
|F|F-JF---7F7-L7L|7|
|FFJF7L7F-JF7|JL---7
7-L-JL7||F7|L7F-7F7|
L.L7LFJ|||||FJL7||LJ
L7JLJL-JLJLJL--JLJ.L"""

    for ex, expected in [(ex1, 4), (ex2, 4), (ex3, 8), (ex4, 10)]:
        p = solve_picks(ex)
        rc = solve_raycast(ex)
        assert p == expected and rc == expected, (p, rc, expected)

    data = get_data(day=10, year=2023)
    ans_picks = solve_picks(data)
    ans_raycast = solve_raycast(data)
    assert ans_picks == ans_raycast, (ans_picks, ans_raycast)
    print(ans_picks)
