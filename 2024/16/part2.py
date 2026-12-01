from collections import defaultdict, deque
import heapq
from aocd import get_data

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # E, S, W, N


def solve(data: str) -> int:
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0])
    start = end = None
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                start = (r, c)
            elif grid[r][c] == "E":
                end = (r, c)

    assert start is not None and end is not None
    start_state = (start[0], start[1], 0)
    pq = [(0, start[0], start[1], 0)]
    dist = {start_state: 0}
    preds = defaultdict(list)

    while pq:
        cost, r, c, d = heapq.heappop(pq)
        u = (r, c, d)
        if cost > dist.get(u, float("inf")):
            continue

        # Move forward
        dr, dc = DIRS[d]
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
            v = (nr, nc, d)
            ncost = cost + 1
            old = dist.get(v, float("inf"))
            if ncost < old:
                dist[v] = ncost
                preds[v] = [u]
                heapq.heappush(pq, (ncost, nr, nc, d))
            elif ncost == old:
                preds[v].append(u)

        # Turn left or right
        for nd in ((d + 1) % 4, (d - 1) % 4):
            v = (r, c, nd)
            ncost = cost + 1000
            old = dist.get(v, float("inf"))
            if ncost < old:
                dist[v] = ncost
                preds[v] = [u]
                heapq.heappush(pq, (ncost, r, c, nd))
            elif ncost == old:
                preds[v].append(u)

    best = min(dist[(end[0], end[1], d)] for d in range(4) if (end[0], end[1], d) in dist)

    q = deque()
    seen = set()
    for d in range(4):
        state = (end[0], end[1], d)
        if dist.get(state) == best:
            seen.add(state)
            q.append(state)

    while q:
        curr = q.popleft()
        for prev in preds[curr]:
            if prev not in seen:
                seen.add(prev)
                q.append(prev)

    return len({(r, c) for r, c, _ in seen})


EXAMPLE_1 = """###############
#.......#....E#
#.#.###.#.###.#
#.....#.#...#.#
#.###.#####.#.#
#.#.#.......#.#
#.#.#####.###.#
#...........#.#
###.#.#####.#.#
#...#.....#.#.#
#.#.#.###.#.#.#
#.....#...#.#.#
#.###.#.#.#.#.#
#S..#.....#...#
###############"""

EXAMPLE_2 = """#################
#...#...#...#..E#
#.#.#.#.#.#.#.#.#
#.#.#.#...#...#.#
#.#.#.#.###.#.#.#
#...#.#.#.....#.#
#.#.#.#.#.#####.#
#.#...#.#.#.....#
#.#.#####.#.###.#
#.#.#.......#...#
#.#.###.#####.###
#.#.#...#.....#.#
#.#.#.#####.###.#
#.#.#.........#.#
#.#.#.#########.#
#S#.............#
#################"""


if __name__ == "__main__":
    assert solve(EXAMPLE_1) == 45, solve(EXAMPLE_1)
    assert solve(EXAMPLE_2) == 64, solve(EXAMPLE_2)
    data = get_data(day=16, year=2024)
    print(solve(data))
