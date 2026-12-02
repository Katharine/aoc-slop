from collections import Counter

from aocd import get_data

COLORS = "roygbv"
INDEX = {c: i for i, c in enumerate(COLORS)}


def solve(program: str) -> int:
    counts = Counter(program.strip())
    n = sum(counts.values())
    pos = 0
    total = 0

    for _ in range(n):
        for dist in range(6, 0, -1):
            target = (pos + dist) % 6
            ch = COLORS[target]
            if counts[ch] > 0:
                counts[ch] -= 1
                total += dist
                pos = target
                break

    return total


if __name__ == "__main__":
    assert solve("rybryb") == 32
    assert solve("vrvbvg") == 33
    assert solve("groovyyoyo") == 55
    assert solve("roygbvroygbvroygbv") == 103

    data = get_data(day=2, year=2026)
    print(solve(data))
