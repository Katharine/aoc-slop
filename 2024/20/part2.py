from collections import Counter, deque
from aocd import get_data


def compute_distances(grid: list[str], src: tuple[int, int]) -> list[list[int]]:
    rows, cols = len(grid), len(grid[0])
    dist = [[-1] * cols for _ in range(rows)]
    sr, sc = src
    dist[sr][sc] = 0
    q = deque([(sr, sc)])
    while q:
        r, c = q.popleft()
        nd = dist[r][c] + 1
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and dist[nr][nc] == -1:
                dist[nr][nc] = nd
                q.append((nr, nc))
    return dist


def solve(data: str, min_save: int = 100, max_cheat: int = 20) -> int:
    grid = data.splitlines()
    rows, cols = len(grid), len(grid[0])

    start = end = None
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "S":
                start = (r, c)
            elif ch == "E":
                end = (r, c)

    assert start is not None and end is not None

    dist_s = compute_distances(grid, start)
    dist_e = compute_distances(grid, end)
    base_time = dist_s[end[0]][end[1]]
    threshold = base_time - min_save

    track_cells = [
        (r, c, dist_s[r][c])
        for r in range(rows)
        for c in range(cols)
        if dist_s[r][c] != -1
    ]

    count = 0
    for r, c, ds in track_cells:
        r_min = max(0, r - max_cheat)
        r_max = min(rows - 1, r + max_cheat)
        for nr in range(r_min, r_max + 1):
            dr = abs(nr - r)
            rem = max_cheat - dr
            c_min = max(0, c - rem)
            c_max = min(cols - 1, c + rem)
            row_e = dist_e[nr]
            base = ds + dr
            for nc in range(c_min, c_max + 1):
                de = row_e[nc]
                if de != -1:
                    dc = nc - c if nc >= c else c - nc
                    if base + dc + de <= threshold:
                        count += 1
    return count


def savings_breakdown(data: str, min_save: int = 50, max_cheat: int = 20) -> Counter:
    grid = data.splitlines()
    rows, cols = len(grid), len(grid[0])
    start = end = None
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "S":
                start = (r, c)
            elif ch == "E":
                end = (r, c)

    assert start is not None and end is not None
    dist_s = compute_distances(grid, start)
    dist_e = compute_distances(grid, end)
    base_time = dist_s[end[0]][end[1]]

    counts = Counter()
    for r in range(rows):
        for c in range(cols):
            ds = dist_s[r][c]
            if ds == -1:
                continue
            r_min = max(0, r - max_cheat)
            r_max = min(rows - 1, r + max_cheat)
            for nr in range(r_min, r_max + 1):
                dr = abs(nr - r)
                rem = max_cheat - dr
                c_min = max(0, c - rem)
                c_max = min(cols - 1, c + rem)
                row_e = dist_e[nr]
                for nc in range(c_min, c_max + 1):
                    de = row_e[nc]
                    if de != -1:
                        d = dr + abs(nc - c)
                        if d >= 1:
                            saved = base_time - (ds + d + de)
                            if saved >= min_save:
                                counts[saved] += 1
    return counts


if __name__ == "__main__":
    example = """###############
#...#...#.....#
#.#.#.#.#.###.#
#S#...#.#.#...#
#######.#.#.###
#######.#.#...#
#######.#.###.#
###..E#...#...#
###.#######.###
#...###...#...#
#.#####.#.###.#
#.#...#.#.#...#
#.#.#.#.#.#.###
#...#...#...###
###############"""
    expected = {
        50: 32,
        52: 31,
        54: 29,
        56: 39,
        58: 25,
        60: 23,
        62: 20,
        64: 19,
        66: 12,
        68: 14,
        70: 12,
        72: 22,
        74: 4,
        76: 3,
    }
    actual = dict(savings_breakdown(example, min_save=50, max_cheat=20))
    assert actual == expected, f"Mismatch: {actual} != {expected}"
    assert solve(example, min_save=50, max_cheat=20) == sum(expected.values())

    data = get_data(day=20, year=2024)
    print(solve(data, min_save=100, max_cheat=20))
