from collections import deque
import heapq
from aocd import get_data


def patch_grid(grid: list[str]) -> list[str]:
    starts = [
        (r, c)
        for r, row in enumerate(grid)
        for c, ch in enumerate(row)
        if ch == '@'
    ]
    if len(starts) == 4:
        return grid
    assert len(starts) == 1
    sr, sc = starts[0]
    g = [list(row) for row in grid]
    patch = [
        "@#@",
        "###",
        "@#@",
    ]
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            g[sr + dr][sc + dc] = patch[dr + 1][dc + 1]
    return ["".join(row) for row in g]


def build_poi_graph(grid: list[str]):
    R, C = len(grid), len(grid[0])
    pois = {}  # label -> (r, c)
    pos_to_poi = {}
    start_labels = []
    start_count = 0

    for r in range(R):
        for c in range(C):
            ch = grid[r][c]
            if ch == '@':
                label = f"@{start_count}"
                start_count += 1
                pois[label] = (r, c)
                pos_to_poi[(r, c)] = label
                start_labels.append(label)
            elif 'a' <= ch <= 'z':
                pois[ch] = (r, c)
                pos_to_poi[(r, c)] = ch

    poi_list = sorted(pois.keys())
    poi_idx = {lbl: i for i, lbl in enumerate(poi_list)}
    key_bits = [
        (1 << (ord(lbl) - ord('a'))) if len(lbl) == 1 and 'a' <= lbl <= 'z' else 0
        for lbl in poi_list
    ]
    all_keys_mask = 0
    for b in key_bits:
        all_keys_mask |= b

    adj = [[] for _ in range(len(poi_list))]

    for lbl in poi_list:
        u = poi_idx[lbl]
        sr, sc = pois[lbl]
        visited = {(sr, sc): [0]}
        q = deque([(sr, sc, 0, 0)])
        edges_found = {}

        while q:
            r, c, dist, doors = q.popleft()
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if not (0 <= nr < R and 0 <= nc < C):
                    continue
                cell = grid[nr][nc]
                if cell == '#':
                    continue
                ndoors = doors
                if 'A' <= cell <= 'Z':
                    ndoors |= 1 << (ord(cell) - ord('A'))
                ndist = dist + 1

                prev_masks = visited.get((nr, nc))
                if prev_masks is not None:
                    if any((pm & ndoors) == pm for pm in prev_masks):
                        continue
                    prev_masks.append(ndoors)
                else:
                    visited[(nr, nc)] = [ndoors]

                if (nr, nc) in pos_to_poi and (nr, nc) != (sr, sc):
                    v = poi_idx[pos_to_poi[(nr, nc)]]
                    edges_found.setdefault(v, []).append((ndoors, ndist))
                else:
                    q.append((nr, nc, ndist, ndoors))

        for v, elist in edges_found.items():
            for dm, d in elist:
                adj[u].append((v, d, dm))

    starts = tuple(poi_idx[lbl] for lbl in start_labels)
    return starts, key_bits, all_keys_mask, adj


def solve(data: str) -> int:
    grid = patch_grid(data.strip().splitlines())
    starts, key_bits, all_keys_mask, adj = build_poi_graph(grid)
    n_robots = len(starts)

    # Precompute relevant mask (keys + doors in each robot's component) for caching
    comp_relevant = []
    for s in starts:
        seen = {s}
        q = deque([s])
        rel = 0
        while q:
            u = q.popleft()
            rel |= key_bits[u]
            for v, _, doors in adj[u]:
                rel |= doors
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        comp_relevant.append(rel)

    reach_cache = {}

    def reachable_uncollected(u: int, rel_mask: int):
        key = (u, rel_mask)
        res = reach_cache.get(key)
        if res is not None:
            return res

        # Mini-Dijkstra on the POI graph from u
        pq = [(0, u)]
        dist_map = {u: 0}
        found = []  # list of (v, dist)

        while pq:
            d, x = heapq.heappop(pq)
            if d > dist_map[x]:
                continue
            kb = key_bits[x]
            if x != u and kb and not (rel_mask & kb):
                found.append((x, d))
                # Don't expand past an uncollected key
                continue
            for v, w, doors in adj[x]:
                if (doors & rel_mask) != doors:
                    continue
                nd = d + w
                if nd < dist_map.get(v, 10**18):
                    dist_map[v] = nd
                    heapq.heappush(pq, (nd, v))

        reach_cache[key] = found
        return found

    pq = [(0, starts, 0)]
    best = {(starts, 0): 0}

    while pq:
        dist, positions, mask = heapq.heappop(pq)
        if dist > best.get((positions, mask), 10**18):
            continue
        if mask == all_keys_mask:
            return dist

        for i in range(n_robots):
            u = positions[i]
            rel_mask = mask & comp_relevant[i]
            for v, w in reachable_uncollected(u, rel_mask):
                nmask = mask | key_bits[v]
                npos = positions[:i] + (v,) + positions[i + 1:]
                ndist = dist + w
                state = (npos, nmask)
                if ndist < best.get(state, 10**18):
                    best[state] = ndist
                    heapq.heappush(pq, (ndist, npos, nmask))

    raise ValueError("No solution found")


if __name__ == "__main__":
    data = get_data(day=18, year=2019)
    print(solve(data))
