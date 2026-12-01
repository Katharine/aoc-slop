from collections import deque
from aocd import get_data


def build_axis(coords: list[int]) -> tuple[list[int], dict[int, int]]:
    vals = sorted(set(coords))
    axis = [vals[0] - 1]
    idx_map: dict[int, int] = {}
    for i, v in enumerate(vals):
        idx_map[v] = len(axis)
        axis.append(v)
        if i + 1 < len(vals) and vals[i + 1] > v + 1:
            axis.append(v + 1)
    axis.append(vals[-1] + 1)
    return axis, idx_map


def solve(data: str) -> int:
    points = [tuple(map(int, line.split(","))) for line in data.strip().splitlines()]
    x_axis, x_idx = build_axis([x for x, _ in points])
    y_axis, y_idx = build_axis([y for _, y in points])

    w = len(x_axis)
    h = len(y_axis)
    # 0 = interior/unvisited, 1 = boundary, 2 = outside
    grid = [bytearray(w) for _ in range(h)]

    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]
        ix1, ix2 = sorted((x_idx[x1], x_idx[x2]))
        iy1, iy2 = sorted((y_idx[y1], y_idx[y2]))
        for iy in range(iy1, iy2 + 1):
            row = grid[iy]
            for ix in range(ix1, ix2 + 1):
                row[ix] = 1

    # Flood fill outside from (0, 0)
    grid[0][0] = 2
    q = deque([(0, 0)])
    while q:
        r, c = q.popleft()
        if r > 0 and grid[r - 1][c] == 0:
            grid[r - 1][c] = 2
            q.append((r - 1, c))
        if r + 1 < h and grid[r + 1][c] == 0:
            grid[r + 1][c] = 2
            q.append((r + 1, c))
        if c > 0 and grid[r][c - 1] == 0:
            grid[r][c - 1] = 2
            q.append((r, c - 1))
        if c + 1 < w and grid[r][c + 1] == 0:
            grid[r][c + 1] = 2
            q.append((r, c + 1))

    # 2D prefix sums of outside cells (value == 2)
    ps = [[0] * (w + 1) for _ in range(h + 1)]
    for r in range(h):
        row = grid[r]
        ps_r = ps[r]
        ps_r1 = ps[r + 1]
        acc = 0
        for c in range(w):
            if row[c] == 2:
                acc += 1
            ps_r1[c + 1] = ps_r[c + 1] + acc

    max_area = 0
    mapped = [(x, y, x_idx[x], y_idx[y]) for x, y in points]
    for i, (x1, y1, ix1, iy1) in enumerate(mapped):
        for x2, y2, ix2, iy2 in mapped[i + 1 :]:
            area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
            if area <= max_area:
                continue
            r1, r2 = (iy1, iy2) if iy1 <= iy2 else (iy2, iy1)
            c1, c2 = (ix1, ix2) if ix1 <= ix2 else (ix2, ix1)
            outside = ps[r2 + 1][c2 + 1] - ps[r1][c2 + 1] - ps[r2 + 1][c1] + ps[r1][c1]
            if outside == 0:
                max_area = area

    return max_area


EXAMPLE = """\
7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3
"""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 24, solve(EXAMPLE)
    data = get_data(day=9, year=2025)
    print(solve(data))
