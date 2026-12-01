import re
from collections import Counter
from aocd import get_data

LINE_RE = re.compile(
    r"^(on|off) x=(-?\d+)\.\.(-?\d+),y=(-?\d+)\.\.(-?\d+),z=(-?\d+)\.\.(-?\d+)$"
)

Cuboid = tuple[int, int, int, int, int, int]


def parse(data: str) -> list[tuple[bool, Cuboid]]:
    steps = []
    for line in data.strip().splitlines():
        m = LINE_RE.match(line.strip())
        assert m is not None, f"Invalid line: {line!r}"
        on = m.group(1) == "on"
        x1, x2, y1, y2, z1, z2 = map(int, m.groups()[1:])
        steps.append((on, (x1, x2, y1, y2, z1, z2)))
    return steps


def intersect(a: Cuboid, b: Cuboid) -> Cuboid | None:
    x1 = max(a[0], b[0])
    x2 = min(a[1], b[1])
    if x1 > x2:
        return None
    y1 = max(a[2], b[2])
    y2 = min(a[3], b[3])
    if y1 > y2:
        return None
    z1 = max(a[4], b[4])
    z2 = min(a[5], b[5])
    if z1 > z2:
        return None
    return (x1, x2, y1, y2, z1, z2)


def volume(c: Cuboid) -> int:
    return (c[1] - c[0] + 1) * (c[3] - c[2] + 1) * (c[5] - c[4] + 1)


def solve(data: str, limit: int | None = 50) -> int:
    bounds = (-limit, limit, -limit, limit, -limit, limit) if limit is not None else None
    cuboids: Counter[Cuboid] = Counter()

    for on, c in parse(data):
        if bounds is not None:
            c = intersect(c, bounds)
            if c is None:
                continue
        updates: Counter[Cuboid] = Counter()
        for existing, weight in cuboids.items():
            inter = intersect(existing, c)
            if inter is not None:
                updates[inter] -= weight
        if on:
            updates[c] += 1
        for k, v in updates.items():
            new_w = cuboids[k] + v
            if new_w == 0:
                del cuboids[k]
            else:
                cuboids[k] = new_w

    return sum(volume(c) * w for c, w in cuboids.items())


if __name__ == "__main__":
    data = get_data(day=22, year=2021)
    print(solve(data))
