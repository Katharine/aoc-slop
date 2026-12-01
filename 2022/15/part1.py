import re
from aocd import get_data

LINE_RE = re.compile(
    r"Sensor at x=(-?\d+), y=(-?\d+): closest beacon is at x=(-?\d+), y=(-?\d+)"
)


def parse(data: str) -> list[tuple[int, int, int, int]]:
    return [tuple(map(int, m)) for m in LINE_RE.findall(data)]


def solve(data: str, target_y: int = 2_000_000) -> int:
    sensors = parse(data)
    intervals: list[tuple[int, int]] = []
    beacons_on_row: set[int] = set()

    for sx, sy, bx, by in sensors:
        if by == target_y:
            beacons_on_row.add(bx)
        dist = abs(sx - bx) + abs(sy - by)
        rem = dist - abs(sy - target_y)
        if rem >= 0:
            intervals.append((sx - rem, sx + rem))

    if not intervals:
        return 0

    intervals.sort()
    merged: list[tuple[int, int]] = [intervals[0]]
    for start, end in intervals[1:]:
        prev_start, prev_end = merged[-1]
        if start <= prev_end + 1:
            merged[-1] = (prev_start, max(prev_end, end))
        else:
            merged.append((start, end))

    covered = sum(end - start + 1 for start, end in merged)
    beacons_in_covered = sum(
        1 for bx in beacons_on_row if any(s <= bx <= e for s, e in merged)
    )
    return covered - beacons_in_covered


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
    assert solve(EXAMPLE, target_y=10) == 26
    data = get_data(day=15, year=2022)
    print(solve(data, target_y=2_000_000))
