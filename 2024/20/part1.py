from collections import Counter, deque
from aocd import get_data


def solve(data: str, min_save: int = 100, max_cheat: int = 2) -> int:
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

    def bfs(src):
        dist = {src: 0}
        q = deque([src])
        while q:
            r, c = q.popleft()
            d = dist[(r, c)]
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in dist:
                    dist[(nr, nc)] = d + 1
                    q.append((nr, nc))
        return dist

    dist_s = bfs(start)
    dist_e = bfs(end)
    base_time = dist_s[end]

    offsets = []
    for dr in range(-max_cheat, max_cheat + 1):
        rem = max_cheat - abs(dr)
        for dc in range(-rem, rem + 1):
            d = abs(dr) + abs(dc)
            if 1 <= d <= max_cheat:
                offsets.append((dr, dc, d))

    count = 0
    for (r, c), ds in dist_s.items():
        for dr, dc, d in offsets:
            target = (r + dr, c + dc)
            de = dist_e.get(target)
            if de is not None:
                saved = base_time - (ds + d + de)
                if saved >= min_save:
                    count += 1
    return count


def savings_breakdown(data: str, max_cheat: int = 2) -> Counter:
    grid = data.splitlines()
    rows, cols = len(grid), len(grid[0])
    start = end = None
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == "S":
                start = (r, c)
            elif ch == "E":
                end = (r, c)

    def bfs(src):
        dist = {src: 0}
        q = deque([src])
        while q:
            r, c = q.popleft()
            d = dist[(r, c)]
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in dist:
                    dist[(nr, nc)] = d + 1
                    q.append((nr, nc))
        return dist

    dist_s = bfs(start)
    dist_e = bfs(end)
    base_time = dist_s[end]

    offsets = []
    for dr in range(-max_cheat, max_cheat + 1):
        rem = max_cheat - abs(dr)
        for dc in range(-rem, rem + 1):
            d = abs(dr) + abs(dc)
            if 1 <= d <= max_cheat:
                offsets.append((dr, dc, d))

    counts = Counter()
    for (r, c), ds in dist_s.items():
        for dr, dc, d in offsets:
            target = (r + dr, c + dc)
            de = dist_e.get(target)
            if de is not None:
                saved = base_time - (ds + d + de)
                if saved > 0:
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
    expected = {2: 14, 4: 14, 6: 2, 8: 4, 10: 2, 12: 3, 20: 1, 36: 1, 38: 1, 40: 1, 64: 1}
    actual = dict(savings_breakdown(example, max_cheat=2))
    assert actual == expected, f"Mismatch: {actual} != {expected}"

    data = get_data(day=20, year=2024)
    print(solve(data, min_save=100, max_cheat=2))
