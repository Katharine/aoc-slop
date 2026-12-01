from collections import defaultdict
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

SLOPES = {
    "^": (-1, 0),
    "v": (1, 0),
    "<": (0, -1),
    ">": (0, 1),
}
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def solve(data: str) -> int:
    grid = data.splitlines()
    H = len(grid)
    W = len(grid[0])
    start = (0, grid[0].index("."))
    goal = (H - 1, grid[H - 1].index("."))

    def neighbors_undirected(r, c):
        res = []
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < H and 0 <= nc < W and grid[nr][nc] != "#":
                res.append((nr, nc))
        return res

    def neighbors_directed(r, c):
        ch = grid[r][c]
        if ch in SLOPES:
            dr, dc = SLOPES[ch]
            nr, nc = r + dr, c + dc
            if 0 <= nr < H and 0 <= nc < W and grid[nr][nc] != "#":
                return [(nr, nc)]
            return []
        return neighbors_undirected(r, c)

    nodes = {start, goal}
    for r in range(H):
        for c in range(W):
            if grid[r][c] != "#" and len(neighbors_undirected(r, c)) >= 3:
                nodes.add((r, c))

    node_list = list(nodes)
    node_id = {pos: i for i, pos in enumerate(node_list)}
    adj = defaultdict(list)

    for u in node_list:
        uid = node_id[u]
        for nxt in neighbors_directed(*u):
            prev = u
            curr = nxt
            dist = 1
            while curr not in nodes:
                cand = [p for p in neighbors_directed(*curr) if p != prev]
                if not cand:
                    curr = None
                    break
                assert len(cand) == 1
                prev, curr = curr, cand[0]
                dist += 1
            if curr is not None and curr != u:
                adj[uid].append((node_id[curr], dist))

    start_id = node_id[start]
    goal_id = node_id[goal]
    best = 0

    def dfs(u, visited_mask, dist):
        nonlocal best
        if u == goal_id:
            if dist > best:
                best = dist
            return
        for v, w in adj[u]:
            bit = 1 << v
            if not (visited_mask & bit):
                dfs(v, visited_mask | bit, dist + w)

    dfs(start_id, 1 << start_id, 0)
    return best


if __name__ == "__main__":
    ex = solve(EXAMPLE)
    assert ex == 94, f"Expected 94, got {ex}"
    print("Example:", ex)
    data = get_data(day=23, year=2023)
    print("Part 1:", solve(data))
