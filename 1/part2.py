from collections import Counter
import math
from aocd import get_data


def solve(data: str) -> int:
    """Return the product of the three least common integer IDs in data."""
    counts = Counter(int(line) for line in data.splitlines() if line.strip())
    if len(counts) < 3:
        raise ValueError("Expected at least 3 distinct IDs")
    bottom_three = [item for item, _ in counts.most_common()[-3:]]
    return math.prod(bottom_three)


EXAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 193050
    data = get_data(day=1, year=2026)
    print(solve(data))
