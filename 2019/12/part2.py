import math
import re
from aocd import get_data


def parse(text: str) -> list[list[int]]:
    moons = []
    for line in text.strip().splitlines():
        nums = [int(x) for x in re.findall(r"-?\d+", line)]
        if nums:
            moons.append(nums)
    return moons


def axis_period(initial: list[int]) -> int:
    p0, p1, p2, p3 = initial
    v0 = v1 = v2 = v3 = 0
    init_p = (p0, p1, p2, p3)
    steps = 0

    while True:
        # Pair (0, 1)
        if p0 < p1:
            v0 += 1
            v1 -= 1
        elif p0 > p1:
            v0 -= 1
            v1 += 1
        # Pair (0, 2)
        if p0 < p2:
            v0 += 1
            v2 -= 1
        elif p0 > p2:
            v0 -= 1
            v2 += 1
        # Pair (0, 3)
        if p0 < p3:
            v0 += 1
            v3 -= 1
        elif p0 > p3:
            v0 -= 1
            v3 += 1
        # Pair (1, 2)
        if p1 < p2:
            v1 += 1
            v2 -= 1
        elif p1 > p2:
            v1 -= 1
            v2 += 1
        # Pair (1, 3)
        if p1 < p3:
            v1 += 1
            v3 -= 1
        elif p1 > p3:
            v1 -= 1
            v3 += 1
        # Pair (2, 3)
        if p2 < p3:
            v2 += 1
            v3 -= 1
        elif p2 > p3:
            v2 -= 1
            v3 += 1

        p0 += v0
        p1 += v1
        p2 += v2
        p3 += v3
        steps += 1

        if v0 == 0 and v1 == 0 and v2 == 0 and v3 == 0 and (p0, p1, p2, p3) == init_p:
            return steps


def solve(text: str) -> int:
    positions = parse(text)
    periods = [axis_period([m[axis] for m in positions]) for axis in range(3)]
    return math.lcm(*periods)


if __name__ == "__main__":
    ex1 = """<x=-1, y=0, z=2>
<x=2, y=-10, z=-7>
<x=4, y=-8, z=8>
<x=3, y=5, z=-1>"""
    assert solve(ex1) == 2772

    ex2 = """<x=-8, y=-10, z=0>
<x=5, y=5, z=10>
<x=2, y=-7, z=3>
<x=9, y=-8, z=-3>"""
    assert solve(ex2) == 4686774924

    data = get_data(day=12, year=2019)
    print(solve(data))
