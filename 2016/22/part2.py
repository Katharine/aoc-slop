import heapq
import re
from aocd import get_data

NODE_RE = re.compile(
    r"/dev/grid/node-x(\d+)-y(\d+)\s+(\d+)T\s+(\d+)T\s+(\d+)T\s+(\d+)%"
)


def parse_nodes(text: str) -> list[tuple[int, int, int, int, int]]:
    nodes = []
    for line in text.splitlines():
        m = NODE_RE.match(line.strip())
        if m:
            x, y, size, used, avail, _ = map(int, m.groups())
            nodes.append((x, y, size, used, avail))
    return nodes


def solve(text: str) -> int:
    nodes = parse_nodes(text)
    max_x = max(x for x, _, _, _, _ in nodes)
    max_y = max(y for _, y, _, _, _ in nodes)

    empty_nodes = [(x, y, size) for x, y, size, used, _ in nodes if used == 0]
    assert len(empty_nodes) == 1, f"Expected 1 empty node, found {len(empty_nodes)}"
    ex0, ey0, empty_size = empty_nodes[0]

    # Nodes whose data cannot fit into the empty node act as immovable walls
    walls = {(x, y) for x, y, _, used, _ in nodes if used > empty_size}

    gx0, gy0 = max_x, 0

    def heuristic(gx: int, gy: int, ex: int, ey: int) -> int:
        d = gx + gy
        if d == 0:
            return 0
        m = abs(ex - gx) + abs(ey - gy) - 1
        return m + 1 + 3 * (d - 1)

    start = (gx0, gy0, ex0, ey0)
    pq: list[tuple[int, int, int, int, int, int]] = [
        (heuristic(gx0, gy0, ex0, ey0), 0, gx0, gy0, ex0, ey0)
    ]
    dist: dict[tuple[int, int, int, int], int] = {start: 0}

    while pq:
        _, steps, gx, gy, ex, ey = heapq.heappop(pq)
        if gx == 0 and gy == 0:
            return steps
        if steps > dist[(gx, gy, ex, ey)]:
            continue
        ns = steps + 1
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nex, ney = ex + dx, ey + dy
            if not (0 <= nex <= max_x and 0 <= ney <= max_y):
                continue
            if (nex, ney) in walls:
                continue
            if nex == gx and ney == gy:
                ngx, ngy = ex, ey
            else:
                ngx, ngy = gx, gy
            state = (ngx, ngy, nex, ney)
            if ns < dist.get(state, 10**9):
                dist[state] = ns
                heapq.heappush(pq, (ns + heuristic(ngx, ngy, nex, ney), ns, ngx, ngy, nex, ney))

    raise RuntimeError("No path found")


if __name__ == "__main__":
    example = """\
Filesystem            Size  Used  Avail  Use%
/dev/grid/node-x0-y0   10T    8T     2T   80%
/dev/grid/node-x0-y1   11T    6T     5T   54%
/dev/grid/node-x0-y2   32T   28T     4T   87%
/dev/grid/node-x1-y0    9T    7T     2T   77%
/dev/grid/node-x1-y1    8T    0T     8T    0%
/dev/grid/node-x1-y2   11T    7T     4T   63%
/dev/grid/node-x2-y0   10T    6T     4T   60%
/dev/grid/node-x2-y1    9T    8T     1T   88%
/dev/grid/node-x2-y2    9T    6T     3T   66%
"""
    assert solve(example) == 7, f"Example failed: {solve(example)}"

    data = get_data(day=22, year=2016)
    print(solve(data))
