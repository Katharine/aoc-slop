import re
from aocd import get_data


def parse(text: str) -> list[list[int]]:
    moons = []
    for line in text.strip().splitlines():
        nums = [int(x) for x in re.findall(r"-?\d+", line)]
        if nums:
            moons.append(nums)
    return moons


def simulate(positions: list[list[int]], steps: int) -> int:
    n = len(positions)
    pos = [p[:] for p in positions]
    vel = [[0, 0, 0] for _ in range(n)]

    for _ in range(steps):
        for i in range(n):
            for j in range(i + 1, n):
                for axis in range(3):
                    if pos[i][axis] < pos[j][axis]:
                        vel[i][axis] += 1
                        vel[j][axis] -= 1
                    elif pos[i][axis] > pos[j][axis]:
                        vel[i][axis] -= 1
                        vel[j][axis] += 1
        for i in range(n):
            for axis in range(3):
                pos[i][axis] += vel[i][axis]

    return sum(
        sum(abs(c) for c in pos[i]) * sum(abs(c) for c in vel[i])
        for i in range(n)
    )


def solve(text: str, steps: int = 1000) -> int:
    return simulate(parse(text), steps)


if __name__ == "__main__":
    ex1 = """<x=-1, y=0, z=2>
<x=2, y=-10, z=-7>
<x=4, y=-8, z=8>
<x=3, y=5, z=-1>"""
    assert solve(ex1, 10) == 179

    ex2 = """<x=-8, y=-10, z=0>
<x=5, y=5, z=10>
<x=2, y=-7, z=3>
<x=9, y=-8, z=-3>"""
    assert solve(ex2, 100) == 1940

    data = get_data(day=12, year=2019)
    print(solve(data, 1000))
