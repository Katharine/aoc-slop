from collections import deque
import heapq
from aocd import get_data


def build_poi_graph(grid):
    R, C = len(grid), len(grid[0])
    pois = {}  # char -> (r, c)
    pos_to_poi = {}
    for r in range(R):
        for c in range(C):
            ch = grid[r][c]
            if ch == '@' or 'a' <= ch <= 'z':
                pois[ch] = (r, c)
                pos_to_poi[(r, c)] = ch

    poi_list = sorted(pois.keys())
    poi_idx = {ch: i for i, ch in enumerate(poi_list)}
    key_bits = {
        poi_idx[ch]: (1 << (ord(ch) - ord('a'))) if 'a' <= ch <= 'z' else 0
        for ch in poi_list
    }
    all_keys_mask = 0
    for b in key_bits.values():
        all_keys_mask |= b

    # adj[u] = list of (v, dist, doors_mask)
    adj = [[] for _ in range(len(poi_list))]

    for ch in poi_list:
        u = poi_idx[ch]
        sr, sc = pois[ch]
        # BFS keeping Pareto-optimal (doors_mask) per cell
        # Since BFS explores in non-decreasing order of dist, any earlier
        # mask `m` that is a subset of `new_mask` dominates `(r, c, new_mask)`.
        visited = {(sr, sc): [0]}
        q = deque([(sr, sc, 0, 0)])
        edges_found = {}  # v -> list of (doors_mask, dist)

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
                    # Do not expand past another POI
                else:
                    q.append((nr, nc, ndist, ndoors))

        for v, elist in edges_found.items():
            for dm, d in elist:
                adj[u].append((v, d, dm))

    return poi_idx['@'], key_bits, all_keys_mask, adj


def solve(data: str) -> int:
    grid = data.strip().splitlines()
    start, key_bits, all_keys_mask, adj = build_poi_graph(grid)

    # Dijkstra over (dist, node, collected_mask)
    pq = [(0, start, 0)]
    best = {(start, 0): 0}

    while pq:
        dist, u, mask = heapq.heappop(pq)
        if dist > best.get((u, mask), 10**18):
            continue
        if mask == all_keys_mask:
            return dist

        for v, w, doors in adj[u]:
            if (doors & mask) != doors:
                continue
            nmask = mask | key_bits[v]
            ndist = dist + w
            state = (v, nmask)
            if ndist < best.get(state, 10**18):
                best[state] = ndist
                heapq.heappush(pq, (ndist, v, nmask))

    raise ValueError("No solution found")


if __name__ == "__main__":
    data = get_data(day=18, year=2019)
    print(solve(data))
