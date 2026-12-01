import re
from aocd import get_data
import numpy as np

CLAIM_RE = re.compile(r"^#(\d+) @ (\d+),(\d+): (\d+)x(\d+)$")


def parse_claims(data: str) -> list[tuple[int, int, int, int, int]]:
    claims = []
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        m = CLAIM_RE.match(line)
        if not m:
            raise ValueError(f"Invalid claim line: {line!r}")
        claims.append(tuple(int(x) for x in m.groups()))
    return claims


def solve(data: str) -> int:
    claims = parse_claims(data)
    if not claims:
        raise ValueError("No claims provided")
    max_x = max(x + w for _, x, _, w, _ in claims)
    max_y = max(y + h for _, _, y, _, h in claims)
    grid = np.zeros((max_y, max_x), dtype=np.int32)
    for _, x, y, w, h in claims:
        grid[y : y + h, x : x + w] += 1

    intact = [
        claim_id
        for claim_id, x, y, w, h in claims
        if np.all(grid[y : y + h, x : x + w] == 1)
    ]
    if len(intact) != 1:
        raise ValueError(f"Expected 1 intact claim, found {intact}")
    return intact[0]


if __name__ == "__main__":
    example = """#1 @ 1,3: 4x4
#2 @ 3,1: 4x4
#3 @ 5,5: 2x2"""
    assert solve(example) == 3, f"Expected 3, got {solve(example)}"

    data = get_data(day=3, year=2018)
    print(solve(data))
