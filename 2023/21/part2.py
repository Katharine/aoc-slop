from collections import deque
from aocd import get_data

EXAMPLE = """\
...........
.....###.#.
.###.##..#.
..#.#...#..
....#.#....
.##..S####.
.##..#...#.
.......##..
.##.#.####.
.##..##.##.
..........."""


def solve(data: str, steps: int = 26501365) -> int:
    grid = data.splitlines()
    h, w = len(grid), len(grid[0])
    assert h == w
    n = h

    start = None
    for r, row in enumerate(grid):
        c = row.find("S")
        if c != -1:
            start = (r, c)
            break
    assert start is not None

    # Check if row and col of S and all borders are rock-free (true for AoC inputs),
    # in which case period = n; otherwise period = 2 * n keeps parity constant.
    sr, sc = start
    clear_axes = (
        all(ch != "#" for ch in grid[sr])
        and all(grid[r][sc] != "#" for r in range(n))
        and all(ch != "#" for ch in grid[0])
        and all(ch != "#" for ch in grid[-1])
        and all(grid[r][0] != "#" for r in range(n))
        and all(grid[r][-1] != "#" for r in range(n))
    )
    period = n if clear_axes else 2 * n
    rem = steps % period

    q = deque([start])
    visited = {start}
    counts = [1, 0]

    if steps == 0:
        return 1

    samples: list[tuple[int, int]] = []  # (k, count) where step = rem + k * period
    if rem == 0:
        samples.append((0, 1))

    step = 0
    while True:
        step += 1
        nq = deque()
        while q:
            r, c = q.popleft()
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if (nr, nc) not in visited and grid[nr % h][nc % w] != "#":
                    visited.add((nr, nc))
                    nq.append((nr, nc))
        counts[step % 2] += len(nq)
        q = nq

        if step == steps:
            return counts[step % 2]

        if step % period == rem:
            k = (step - rem) // period
            samples.append((k, counts[step % 2]))
            # Wait until we have at least 4 samples and the last two second differences agree
            if len(samples) >= 4:
                y0, y1, y2, y3 = (s[1] for s in samples[-4:])
                d2_prev = y2 - 2 * y1 + y0
                d2_curr = y3 - 2 * y2 + y1
                if d2_prev == d2_curr:
                    # Extrapolate using the quadratic through the last 3 points (shifted to x=0,1,2)
                    k0 = samples[-3][0]
                    target_k = (steps - rem) // period
                    x = target_k - k0
                    y0, y1, y2 = (s[1] for s in samples[-3:])
                    a2 = y2 - 2 * y1 + y0  # 2 * a
                    b = y1 - y0
                    # f(x) = y0 + b * x + a2 * x * (x - 1) // 2
                    return y0 + b * x + (a2 * x * (x - 1)) // 2


if __name__ == "__main__":
    assert solve(EXAMPLE, 6) == 16
    assert solve(EXAMPLE, 10) == 50
    assert solve(EXAMPLE, 50) == 1594
    assert solve(EXAMPLE, 100) == 6536
    assert solve(EXAMPLE, 500) == 167004
    assert solve(EXAMPLE, 1000) == 668697
    assert solve(EXAMPLE, 5000) == 16733044

    data = get_data(day=21, year=2023)
    print(solve(data, 26501365))
