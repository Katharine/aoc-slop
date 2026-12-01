import heapq
import re
from aocd import get_data

LINE_RE = re.compile(r"pos=<(-?\d+),(-?\d+),(-?\d+)>, r=(\d+)")


def parse(data: str) -> list[tuple[int, int, int, int]]:
    bots = []
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        m = LINE_RE.fullmatch(line)
        assert m, f"Unexpected line: {line}"
        bots.append(tuple(int(g) for g in m.groups()))
    return bots


def box_dist_to_origin(x0: int, y0: int, z0: int, size: int) -> int:
    hi_x = x0 + size - 1
    hi_y = y0 + size - 1
    hi_z = z0 + size - 1
    dx = x0 if x0 > 0 else (-hi_x if hi_x < 0 else 0)
    dy = y0 if y0 > 0 else (-hi_y if hi_y < 0 else 0)
    dz = z0 if z0 > 0 else (-hi_z if hi_z < 0 else 0)
    return dx + dy + dz


def count_in_box(
    bots: list[tuple[int, int, int, int]], x0: int, y0: int, z0: int, size: int
) -> int:
    hi_x = x0 + size - 1
    hi_y = y0 + size - 1
    hi_z = z0 + size - 1
    cnt = 0
    for bx, by, bz, r in bots:
        d = 0
        if bx < x0:
            d += x0 - bx
        elif bx > hi_x:
            d += bx - hi_x
        if by < y0:
            d += y0 - by
        elif by > hi_y:
            d += by - hi_y
        if bz < z0:
            d += z0 - bz
        elif bz > hi_z:
            d += bz - hi_z
        if d <= r:
            cnt += 1
    return cnt


def solve(data: str) -> int:
    bots = parse(data)
    min_x = min(min(x - r for x, _, _, r in bots), 0)
    max_x = max(max(x + r for x, _, _, r in bots), 0)
    min_y = min(min(y - r for _, y, _, r in bots), 0)
    max_y = max(max(y + r for _, y, _, r in bots), 0)
    min_z = min(min(z - r for _, _, z, r in bots), 0)
    max_z = max(max(z + r for _, _, z, r in bots), 0)

    span = max(max_x - min_x + 1, max_y - min_y + 1, max_z - min_z + 1)
    size = 1
    while size < span:
        size *= 2

    # Priority queue ordered by: (-upper_bound_bots, min_dist_to_origin, size, x0, y0, z0)
    pq: list[tuple[int, int, int, int, int, int]] = []
    init_count = count_in_box(bots, min_x, min_y, min_z, size)
    init_dist = box_dist_to_origin(min_x, min_y, min_z, size)
    heapq.heappush(pq, (-init_count, init_dist, size, min_x, min_y, min_z))

    while pq:
        neg_cnt, dist, sz, x0, y0, z0 = heapq.heappop(pq)
        if sz == 1:
            return dist
        half = sz // 2
        for dx in (0, half):
            nx = x0 + dx
            for dy in (0, half):
                ny = y0 + dy
                for dz in (0, half):
                    nz = z0 + dz
                    c = count_in_box(bots, nx, ny, nz, half)
                    if c > 0:
                        d = box_dist_to_origin(nx, ny, nz, half)
                        heapq.heappush(pq, (-c, d, half, nx, ny, nz))

    return 0


EXAMPLE = """\
pos=<10,12,12>, r=2
pos=<12,14,12>, r=2
pos=<16,12,12>, r=4
pos=<14,14,14>, r=6
pos=<50,50,50>, r=200
pos=<10,10,10>, r=5
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 36
    data = get_data(day=23, year=2018)
    print(solve(data))
