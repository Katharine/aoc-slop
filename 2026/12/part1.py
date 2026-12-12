from collections import deque
import heapq
from aocd import get_data

DOORS = ("T", "B", "L", "R")


def parse_input(raw: str):
    rooms = {}
    for block in raw.strip().split("\n\n\n"):
        lines = [line for line in block.splitlines() if line]
        name = lines[0].split('"')[1]
        k = len(lines[1])
        rec = lines[1 : 1 + k]
        mun = lines[1 + k :]
        rooms[name] = (k, rec, mun)
    return rooms


def mundane_dists(k: int, mun: list[str]) -> dict[str, dict[str, int]]:
    mid = k // 2
    door_pos = {"T": (0, mid), "B": (k - 1, mid), "L": (mid, 0), "R": (mid, k - 1)}
    dists = {}
    for d_start, start in door_pos.items():
        q = deque([(start, 0)])
        seen = {start: 0}
        while q:
            r, c = q[0][0]
            dist = q[0][1]
            q.popleft()
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < k and 0 <= nc < k and mun[nr][nc] == "." and (nr, nc) not in seen:
                    seen[(nr, nc)] = dist + 1
                    q.append(((nr, nc), dist + 1))
        dists[d_start] = {
            d_end: seen[pos]
            for d_end, pos in door_pos.items()
            if d_end != d_start and pos in seen
        }
    return dists


def solve(raw: str, expansions: int = 8) -> int:
    rooms = parse_input(raw)
    cur = {name: mundane_dists(k, mun) for name, (k, _, mun) in rooms.items()}

    for _ in range(expansions + 1):
        nxt = {}
        for name, (k, rec, _) in rooms.items():
            mid = k // 2
            mid_ports = {
                "T": (0, mid, "T"),
                "B": (k - 1, mid, "B"),
                "L": (mid, 0, "L"),
                "R": (mid, k - 1, "R"),
            }
            dmap = {}
            for s, start in mid_ports.items():
                dist = {start: 0}
                pq = [(0, start)]
                while pq:
                    d, (r, c, side) = heapq.heappop(pq)
                    if d > dist[(r, c, side)]:
                        continue
                    rname = rec[r][c]
                    for nside, w in cur[rname][side].items():
                        v = (r, c, nside)
                        nd = d + w
                        if nd < dist.get(v, 10**30):
                            dist[v] = nd
                            heapq.heappush(pq, (nd, v))
                    if side == "T" and r > 0:
                        v = (r - 1, c, "B")
                    elif side == "B" and r < k - 1:
                        v = (r + 1, c, "T")
                    elif side == "L" and c > 0:
                        v = (r, c - 1, "R")
                    elif side == "R" and c < k - 1:
                        v = (r, c + 1, "L")
                    else:
                        v = None
                    if v is not None:
                        nd = d + 1
                        if nd < dist.get(v, 10**30):
                            dist[v] = nd
                            heapq.heappush(pq, (nd, v))
                dmap[s] = {
                    end_s: dist[pos]
                    for end_s, pos in mid_ports.items()
                    if end_s != s and pos in dist
                }
            nxt[name] = dmap
        cur = nxt

    return cur["T"]["L"]["R"]


if __name__ == "__main__":
    data = get_data(day=12, year=2026)
    print(solve(data, expansions=8))
