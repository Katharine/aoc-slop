from collections import Counter
from itertools import product
from aocd import get_data

NEIGHBORS_4D = [d for d in product((-1, 0, 1), repeat=4) if any(d)]


def parse(data: str) -> set[tuple[int, int, int, int]]:
    active = set()
    for y, line in enumerate(data.splitlines()):
        for x, ch in enumerate(line.strip()):
            if ch == "#":
                active.add((x, y, 0, 0))
    return active


def step(active: set[tuple[int, int, int, int]]) -> set[tuple[int, int, int, int]]:
    counts: Counter[tuple[int, int, int, int]] = Counter()
    for x, y, z, w in active:
        for dx, dy, dz, dw in NEIGHBORS_4D:
            counts[(x + dx, y + dy, z + dz, w + dw)] += 1
    return {
        pos
        for pos, cnt in counts.items()
        if cnt == 3 or (cnt == 2 and pos in active)
    }


def solve(data: str, cycles: int = 6) -> int:
    active = parse(data)
    for _ in range(cycles):
        active = step(active)
    return len(active)


if __name__ == "__main__":
    example = """.#.
..#
###"""
    assert solve(example) == 848, f"Expected 848, got {solve(example)}"
    data = get_data(day=17, year=2020)
    print(solve(data))
