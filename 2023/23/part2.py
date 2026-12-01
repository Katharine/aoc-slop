from collections import defaultdict
import time
from aocd import get_data

EXAMPLE = """#.#####################
#.......#########...###
#######.#########.#.###
###.....#.>.>.###.#.###
###v#####.#v#.###.#.###
###.>...#.#.#.....#...#
###v###.#.#.#########.#
###...#.#.#.......#...#
#####.#.#.#######.#.###
#.....#.#.#.......#...#
#.#####.#.#.#########v#
#.#...#...#...###...>.#
#.#.#v#######v###.###v#
#...#.>.#...>.>.#.###.#
#####v#.#.###v#.#.###.#
#.....#...#...#.#.#...#
#.#########.###.#.#.###
#...###...#...#...#.###
###.###.#.###v#####v###
#...#...#.#.>.>.#.>.###
#.###.###.#.###.#.#v###
#.....###...###...#...#
#####################.#"""

DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def solve(data: str) -> int:
    grid = data.splitlines()
    H = len(grid)
    W = len(grid[0])
    start = (0, grid[0].index("."))
    goal = (H - 1, grid[H - 1].index("."))

    def neighbors(r, c):
        res = []
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < H and 0 <= nc < W and grid[nr][nc] != "#":
                res.append((nr, nc))
        return res

    nodes = {start, goal}
    for r in range(H):
        for c in range(W):
            if grid[r][c] != "#" and len(neighbors(r, c)) >= 3:
                nodes.add((r, c))

    node_list = list(nodes)
    node_id = {pos: i for i, pos in enumerate(node_list)}
    edge_max = defaultdict(int)

    for u in node_list:
        uid = node_id[u]
        for nxt in neighbors(*u):
            prev = u
            curr = nxt
            dist = 1
            while curr not in nodes:
                cand = [p for p in neighbors(*curr) if p != prev]
                if not cand:
                    curr = None
                    break
                assert len(cand) == 1
                prev, curr = curr, cand[0]
                dist += 1
            if curr is not None and curr != u:
                vid = node_id[curr]
                if dist > edge_max[(uid, vid)]:
                    edge_max[(uid, vid)] = dist

    n = len(node_list)
    adj = [[] for _ in range(n)]
    for (u, v), w in edge_max.items():
        adj[u].append((v, w))

    for u in range(n):
        adj[u].sort(key=lambda x: -x[1])

    start_id = node_id[start]
    goal_id = node_id[goal]
    extra = 0

    # Reduce degree-1 start and goal nodes directly
    if len(adj[start_id]) == 1 and adj[start_id][0][0] != goal_id:
        s_next, w_s = adj[start_id][0]
        extra += w_s
        adj[s_next] = [(v, w) for v, w in adj[s_next] if v != start_id]
        adj[start_id] = []
        start_id = s_next

    if len(adj[goal_id]) == 1 and adj[goal_id][0][0] != start_id:
        g_prev, w_g = adj[goal_id][0]
        extra += w_g
        adj[g_prev] = [(v, w) for v, w in adj[g_prev] if v != goal_id]
        adj[goal_id] = []
        goal_id = g_prev

    if start_id == goal_id:
        return extra

    # Re-index active nodes cleanly for tighter bitmask / list access
    active = [u for u in range(n) if adj[u]]
    remap = {u: i for i, u in enumerate(active)}
    m = len(active)
    adj_m = [
        [(remap[v], w, 1 << remap[v]) for v, w in adj[u] if v in remap]
        for u in active
    ]
    s_m = remap[start_id]
    g_m = remap[goal_id]

    max_e = [max((w for _, w, _ in adj_m[u]), default=0) for u in range(m)]
    init_rem = sum(max_e[u] for u in range(m) if u != s_m and u != g_m)

    best = 0

    def dfs(u, mask, dist, rem):
        nonlocal best
        if u == g_m:
            if dist > best:
                best = dist
            return
        if dist + max_e[u] + rem <= best:
            return
        for v, w, bit in adj_m[u]:
            if not (mask & bit):
                dfs(
                    v,
                    mask | bit,
                    dist + w,
                    rem - (0 if v == g_m else max_e[v]),
                )

    dfs(s_m, 1 << s_m, 0, init_rem)
    return best + extra


if __name__ == "__main__":
    ex = solve(EXAMPLE)
    assert ex == 154, f"Expected 154, got {ex}"
    print("Example:", ex)
    t0 = time.perf_counter()
    data = get_data(day=23, year=2023)
    ans = solve(data)
    dt = time.perf_counter() - t0
    print(f"Part 2: {ans} ({dt:.2f}s)")
