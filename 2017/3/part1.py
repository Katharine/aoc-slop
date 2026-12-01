import math
from aocd import get_data


def solve(n: int) -> int:
    if n == 1:
        return 0
    k = (math.isqrt(n - 1) + 1) // 2
    side = 2 * k
    offset = n - (2 * k - 1) ** 2
    return k + abs((offset % side) - k)


if __name__ == "__main__":
    assert solve(1) == 0
    assert solve(12) == 3
    assert solve(23) == 2
    assert solve(1024) == 31

    data = get_data(day=3, year=2017).strip()
    print(solve(int(data)))
