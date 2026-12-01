import re
from aocd import get_data

LINE_RE = re.compile(
    r"Sensor at x=(-?\d+), y=(-?\d+): closest beacon is at x=(-?\d+), y=(-?\d+)"
)


def parse(data: str) -> list[tuple[int, int, int]]:
    sensors = []
    for m in LINE_RE.findall(data):
        sx, sy, bx, by = map(int, m)
        sensors.append((sx, sy, abs(sx - bx) + abs(sy - by)))
    return sensors


def find_gap(intervals: list[tuple[int, int]], lo: int, hi: int) -> int | None:
    if lo > hi:
        return None
    intervals.sort()
    cur = lo
    for s, e in intervals:
        if e < cur:
            continue
        if s > cur:
            return cur
        cur = e + 1
        if cur > hi:
            return None
    return cur if cur <= hi else None


def find_beacon(sensors: list[tuple[int, int, int]], limit: int) -> tuple[int, int]:
    u_candidates: set[int] = set()
    v_candidates: set[int] = set()
    for sx, sy, d in sensors:
        u_candidates.add(sx + sy - d - 1)
        u_candidates.add(sx + sy + d + 1)
        v_candidates.add(sx - sy - d - 1)
        v_candidates.add(sx - sy + d + 1)

    for u in u_candidates:
        lo = max(0, u - limit)
        hi = min(limit, u)
        if lo > hi:
            continue
        intervals = []
        for sx, sy, d in sensors:
            if sx + sy - d <= u <= sx + sy + d:
                x_lo = (u + sx - sy - d + 1) // 2
                x_hi = (u + sx - sy + d) // 2
                intervals.append((x_lo, x_hi))
        x = find_gap(intervals, lo, hi)
        if x is not None:
            return (x, u - x)

    for v in v_candidates:
        lo = max(0, v)
        hi = min(limit, limit + v)
        if lo > hi:
            continue
        intervals = []
        for sx, sy, d in sensors:
            if sx - sy - d <= v <= sx - sy + d:
                x_lo = (v + sx + sy - d + 1) // 2
                x_hi = (v + sx + sy + d) // 2
                intervals.append((x_lo, x_hi))
        x = find_gap(intervals, lo, hi)
        if x is not None:
            return (x, x - v)

    for x in (0, limit):
        intervals = []
        for sx, sy, d in sensors:
            rem = d - abs(sx - x)
            if rem >= 0:
                intervals.append((sy - rem, sy + rem))
        y = find_gap(intervals, 0, limit)
        if y is not None:
            return (x, y)

    raise ValueError("No beacon found")


def solve(data: str, limit: int = 4_000_000) -> int:
    sensors = parse(data)
    x, y = find_beacon(sensors, limit)
    assert 0 <= x <= limit and 0 <= y <= limit
    assert all(abs(x - sx) + abs(y - sy) > d for sx, sy, d in sensors)
    return x * 4_000_000 + y


EXAMPLE = """\
Sensor at x=2, y=18: closest beacon is at x=-2, y=15
Sensor at x=9, y=16: closest beacon is at x=10, y=16
Sensor at x=13, y=2: closest beacon is at x=15, y=3
Sensor at x=12, y=14: closest beacon is at x=10, y=16
Sensor at x=10, y=20: closest beacon is at x=10, y=16
Sensor at x=14, y=17: closest beacon is at x=10, y=16
Sensor at x=8, y=7: closest beacon is at x=2, y=10
Sensor at x=2, y=0: closest beacon is at x=2, y=10
Sensor at x=0, y=11: closest beacon is at x=2, y=10
Sensor at x=20, y=14: closest beacon is at x=25, y=17
Sensor at x=17, y=20: closest beacon is at x=21, y=22
Sensor at x=16, y=7: closest beacon is at x=15, y=3
Sensor at x=14, y=3: closest beacon is at x=15, y=3
Sensor at x=20, y=1: closest beacon is at x=15, y=3
"""


if __name__ == "__main__":
    assert solve(EXAMPLE, limit=20) == 56000011
    data = get_data(day=15, year=2022)
    print(solve(data, limit=4_000_000))
