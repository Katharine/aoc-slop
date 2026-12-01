import math
from aocd import get_data


def count_ways(time: int, distance: int) -> int:
    disc = time * time - 4 * distance
    if disc <= 0:
        return 0
    s = math.isqrt(disc)
    lo = (time - s) // 2
    while lo * (time - lo) <= distance:
        lo += 1
    while lo > 0 and (lo - 1) * (time - (lo - 1)) > distance:
        lo -= 1
    return max(0, time - 2 * lo + 1)


def solve(data: str) -> int:
    lines = data.strip().splitlines()
    time = int("".join(lines[0].split()[1:]))
    distance = int("".join(lines[1].split()[1:]))
    return count_ways(time, distance)


if __name__ == "__main__":
    example = """Time:      7  15   30
Distance:  9  40  200
"""
    assert solve(example) == 71503, solve(example)
    data = get_data(day=6, year=2023)
    print(solve(data))
