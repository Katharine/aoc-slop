from collections import Counter
import re
from aocd import get_data

EXAMPLE = """0,9 -> 5,9
8,0 -> 0,8
9,4 -> 3,4
2,2 -> 2,1
7,0 -> 7,4
6,4 -> 2,0
0,9 -> 2,9
3,4 -> 1,4
0,0 -> 8,8
5,5 -> 8,2"""


def solve(text: str) -> int:
    counts = Counter()
    for line in text.strip().splitlines():
        x1, y1, x2, y2 = map(int, re.findall(r"-?\d+", line))
        assert x1 == x2 or y1 == y2 or abs(x2 - x1) == abs(y2 - y1)
        dx = (x2 > x1) - (x2 < x1)
        dy = (y2 > y1) - (y2 < y1)
        steps = max(abs(x2 - x1), abs(y2 - y1))
        for i in range(steps + 1):
            counts[(x1 + i * dx, y1 + i * dy)] += 1
    return sum(1 for v in counts.values() if v >= 2)


if __name__ == "__main__":
    assert solve(EXAMPLE) == 12, f"Expected 12, got {solve(EXAMPLE)}"
    data = get_data(day=5, year=2021)
    print(solve(data))
