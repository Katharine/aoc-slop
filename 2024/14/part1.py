import math
import re
from aocd import get_data

ROBOT_RE = re.compile(r"p=(-?\d+),(-?\d+) v=(-?\d+),(-?\d+)")


def parse(data: str) -> list[tuple[int, int, int, int]]:
    robots = []
    for line in data.strip().splitlines():
        m = ROBOT_RE.fullmatch(line.strip())
        if not m:
            raise ValueError(f"Unrecognized line: {line!r}")
        robots.append(tuple(int(v) for v in m.groups()))
    return robots


def solve(data: str, width: int = 101, height: int = 103, seconds: int = 100) -> int:
    robots = parse(data)
    mid_x = width // 2
    mid_y = height // 2
    quads = [0, 0, 0, 0]
    for x, y, vx, vy in robots:
        nx = (x + seconds * vx) % width
        ny = (y + seconds * vy) % height
        if nx == mid_x or ny == mid_y:
            continue
        idx = (0 if nx < mid_x else 1) + (0 if ny < mid_y else 2)
        quads[idx] += 1
    return math.prod(quads)


if __name__ == "__main__":
    example = """p=0,4 v=3,-3
p=6,3 v=-1,-3
p=10,3 v=-1,2
p=2,0 v=2,-1
p=0,0 v=1,3
p=3,0 v=-2,-2
p=7,6 v=-1,-3
p=3,0 v=-1,-2
p=9,3 v=2,3
p=7,3 v=-1,2
p=2,4 v=2,-3
p=9,5 v=-3,-3
"""
    assert solve(example, width=11, height=7, seconds=100) == 12
    data = get_data(day=14, year=2024)
    print(solve(data))
