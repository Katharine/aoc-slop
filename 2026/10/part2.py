import heapq
from collections import deque
from math import prod

DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))


def parse_region(region_text: str):
    grid = region_text.splitlines()
    rows, cols = len(grid), len(grid[0])
    visited = set()
    comps = []

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "#" and (r, c) not in visited:
                q = deque([(r, c)])
                visited.add((r, c))
                nodes = []
                while q:
                    cr, cc = q.popleft()
                    nodes.append((cr, cc))
                    for dr, dc in DIRS:
                        nr, nc = cr + dr, cc + dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#" and (nr, nc) not in visited:
                            visited.add((nr, nc))
                            q.append((nr, nc))

                idx_map = {pos: i for i, pos in enumerate(nodes)}
                n = len(nodes)
                nxt = [[0] * n for _ in range(4)]
                rev = [[[] for _ in range(n)] for _ in range(4)]
                start = goal = -1
                for i, (cr, cc) in enumerate(nodes):
                    if grid[cr][cc] == "@":
                        start = i
                    elif grid[cr][cc] == "S":
                        goal = i
                    for d, (dr, dc) in enumerate(DIRS):
                        ni = idx_map.get((cr + dr, cc + dc), i)
                        nxt[d][i] = ni
                        rev[d][ni].append(i)
                assert start != -1 and goal != -1
                comps.append((n, nxt, rev, start, goal))

    return comps


def solve_region(region_text: str) -> int:
    comps = parse_region(region_text)
    k = len(comps)

    d1 = []
    for n, _nxt, rev, _start, goal in comps:
        dist = [-1] * n
        dist[goal] = 0
        q = deque([goal])
        while q:
            u = q.popleft()
            du = dist[u]
            for d in range(4):
                for p in rev[d][u]:
                    if dist[p] == -1:
                        dist[p] = du + 1
                        q.append(p)
        d1.append(dist)

    pairs = []
    if k >= 2 and all(c[0] <= 150 for c in comps):
        for i in range(k):
            ni, _nxti, revi, _si, gi = comps[i]
            for j in range(i + 1, k):
                nj, _nxtj, revj, _sj, gj = comps[j]
                dist2 = [-1] * (ni * nj)
                gidx = gi * nj + gj
                dist2[gidx] = 0
                q = deque([gidx])
                while q:
                    uv = q.popleft()
                    u, v = divmod(uv, nj)
                    duv = dist2[uv]
                    for d in range(4):
                        for pu in revi[d][u]:
                            base = pu * nj
                            for pv in revj[d][v]:
                                idx2 = base + pv
                                if dist2[idx2] == -1:
                                    dist2[idx2] = duv + 1
                                    q.append(idx2)
                pairs.append((i, j, nj, dist2))

    start_state = tuple(c[3] for c in comps)
    goal_state = tuple(c[4] for c in comps)

    def heuristic(st: tuple[int, ...]) -> int:
        best = max(d1[i][st[i]] for i in range(k))
        for i, j, nj, dist2 in pairs:
            v = dist2[st[i] * nj + st[j]]
            if v > best:
                best = v
        return best

    pq = [(heuristic(start_state), 0, start_state)]
    g_score = {start_state: 0}

    while pq:
        _f, g, st = heapq.heappop(pq)
        if g > g_score.get(st, 10**9):
            continue
        if st == goal_state:
            return g
        ng = g + 1
        for d in range(4):
            nst = tuple(comps[i][1][d][st[i]] for i in range(k))
            if ng < g_score.get(nst, 10**9):
                g_score[nst] = ng
                heapq.heappush(pq, (ng + heuristic(nst), ng, nst))

    raise RuntimeError("No solution found")


def solve(text: str) -> int:
    regions = [r for r in text.strip().split("\n\n") if r.strip()]
    return prod(solve_region(region) for region in regions)


if __name__ == "__main__":
    example = """###################
#@#...#@....#@....#
#.#.#.#.###.#.#####
#...#.#.#.#.#.#...#
#.#####.#.#.#.#.#.#
#....S#...#S#...#S#
###################

#########################
#@..#.#@....#@..#.#@....#
#.###.#.#####.#.#.#####.#
#.....#.#...#.#.#.#.#...#
#####.#.#.###.###.#.#.###
#....S#....S#....S#....S#
#########################

#########################
#@..#...#@....#.#@......#
#.#.#.#.#.#####.#.#.#####
#.#...#.#.#.....#.#.....#
#.#######.#.###.#.#####.#
#...#...#.#...#.#.#...#.#
#.#.#.###.###.#.#.###.#.#
#.#....S#.....#S#...#..S#
#########################"""
    assert solve(example) == 21 * 16 * 34

    from aocd import get_data

    data = get_data(day=10, year=2026)
    print(solve(data))
