from aocd import get_data
from part1 import build_distances


def solve(data: str, min_doors: int = 1000) -> int:
    dist = build_distances(data)
    return sum(1 for d in dist.values() if d >= min_doors)


if __name__ == "__main__":
    assert solve("^WNE$", min_doors=2) == 2
    assert solve("^WNE$", min_doors=3) == 1
    assert solve("^ENWWW(NEEE|SSE(EE|N))$", min_doors=0) == 16
    assert solve("^ENWWW(NEEE|SSE(EE|N))$", min_doors=10) == 1

    data = get_data(day=20, year=2018)
    print(solve(data))
