import re
from aocd import get_data


def parse(data: str) -> tuple[int, int, int, int]:
    m = re.search(r"x=(-?\d+)\.\.(-?\d+),\s*y=(-?\d+)\.\.(-?\d+)", data)
    assert m is not None
    return tuple(int(g) for g in m.groups())


def hits(vx: int, vy: int, x1: int, x2: int, y1: int, y2: int) -> bool:
    x = 0
    y = 0
    while x <= x2 and y >= y1:
        x += vx
        y += vy
        if x1 <= x <= x2 and y1 <= y <= y2:
            return True
        if vx > 0:
            vx -= 1
        elif vx < 0:
            vx += 1
        vy -= 1
    return False


def solve(data: str) -> int:
    x1, x2, y1, y2 = parse(data)
    count = 0
    for vx in range(1, x2 + 1):
        if vx * (vx + 1) // 2 < x1:
            continue
        for vy in range(y1, -y1 + 1):
            if hits(vx, vy, x1, x2, y1, y2):
                count += 1
    return count


if __name__ == "__main__":
    example = "target area: x=20..30, y=-10..-5"
    assert solve(example) == 112, f"Expected 112, got {solve(example)}"
    data = get_data(day=17, year=2021)
    print(solve(data))
