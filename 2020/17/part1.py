from collections import Counter
from itertools import product
from aocd import get_data

NEIGHBORS_3D = [d for d in product((-1, 0, 1), repeat=3) if any(d)]


def parse(data: str) -> set[tuple[int, int, int]]:
    active = set()
    for y, line in enumerate(data.splitlines()):
        for x, ch in enumerate(line.strip()):
            if ch == "#":
                active.add((x, y, 0))
    return active


def step(active: set[tuple[int, int, int]]) -> set[tuple[int, int, int]]:
    counts: Counter[tuple[int, int, int]] = Counter()
    for x, y, z in active:
        for dx, dy, dz in NEIGHBORS_3D:
            counts[(x + dx, y + dy, z + dz)] += 1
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
    assert solve(example) == 112, f"Expected 112, got {solve(example)}"
    data = get_data(day=17, year=2020)
    print(solve(data))
