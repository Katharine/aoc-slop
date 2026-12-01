from collections import defaultdict, deque
from aocd import get_data


def parse_bricks(data: str) -> list[tuple[int, int, int, int, int, int]]:
    bricks = []
    for line in data.strip().splitlines():
        a, b = line.split("~")
        x1, y1, z1 = map(int, a.split(","))
        x2, y2, z2 = map(int, b.split(","))
        if x1 > x2:
            x1, x2 = x2, x1
        if y1 > y2:
            y1, y2 = y2, y1
        if z1 > z2:
            z1, z2 = z2, z1
        bricks.append((x1, y1, z1, x2, y2, z2))
    return bricks


def settle(bricks: list[tuple[int, int, int, int, int, int]]):
    bricks = sorted(bricks, key=lambda b: (b[2], b[5], b[0], b[1]))
    top: dict[tuple[int, int], tuple[int, int]] = {}
    supports: dict[int, set[int]] = defaultdict(set)
    supported_by: dict[int, set[int]] = defaultdict(set)

    for idx, (x1, y1, z1, x2, y2, z2) in enumerate(bricks):
        cells = [(x, y) for x in range(x1, x2 + 1) for y in range(y1, y2 + 1)]
        support_z = max((top[c][0] for c in cells if c in top), default=0)
        if support_z > 0:
            for c in cells:
                if c in top and top[c][0] == support_z:
                    sup_idx = top[c][1]
                    supports[sup_idx].add(idx)
                    supported_by[idx].add(sup_idx)
        new_z2 = support_z + (z2 - z1 + 1)
        for c in cells:
            top[c] = (new_z2, idx)

    return len(bricks), supports, supported_by


def chain_reaction(start: int, supports: dict[int, set[int]], supported_by: dict[int, set[int]]) -> int:
    fallen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for v in supports[u]:
            if v not in fallen and supported_by[v].issubset(fallen):
                fallen.add(v)
                q.append(v)
    return len(fallen) - 1


def solve(data: str) -> int:
    bricks = parse_bricks(data)
    n, supports, supported_by = settle(bricks)
    return sum(chain_reaction(i, supports, supported_by) for i in range(n))


EXAMPLE = """1,0,1~1,2,1
0,0,2~2,0,2
0,2,3~2,2,3
0,0,4~0,2,4
2,0,5~2,2,5
0,1,6~2,1,6
1,1,8~1,1,9
"""

if __name__ == "__main__":
    ex_bricks = parse_bricks(EXAMPLE)
    n, sup, sup_by = settle(ex_bricks)
    counts = [chain_reaction(i, sup, sup_by) for i in range(n)]
    assert counts == [6, 0, 0, 0, 0, 1, 0], f"Unexpected example counts: {counts}"
    assert solve(EXAMPLE) == 7
    data = get_data(day=22, year=2023)
    print(solve(data))
