from collections import defaultdict
from aocd import get_data

ALL_NEIGHBORS = (
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1),
)

DIRECTIONS = (
    ((-1, 0), ((-1, -1), (-1, 0), (-1, 1))),  # N
    ((1, 0),  ((1, -1),  (1, 0),  (1, 1))),   # S
    ((0, -1), ((-1, -1), (0, -1), (1, -1))),  # W
    ((0, 1),  ((-1, 1),  (0, 1),  (1, 1))),   # E
)


def parse(data: str) -> set[tuple[int, int]]:
    elves = set()
    for r, line in enumerate(data.splitlines()):
        for c, ch in enumerate(line):
            if ch == "#":
                elves.add((r, c))
    return elves


def step(elves: set[tuple[int, int]], round_idx: int) -> tuple[set[tuple[int, int]], bool]:
    proposals: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    order = [DIRECTIONS[(round_idx + i) % 4] for i in range(4)]

    for r, c in elves:
        if not any((r + dr, c + dc) in elves for dr, dc in ALL_NEIGHBORS):
            continue
        for (mr, mc), checks in order:
            if not any((r + dr, c + dc) in elves for dr, dc in checks):
                proposals[(r + mr, c + mc)].append((r, c))
                break

    moved = False
    new_elves = set(elves)
    for dest, sources in proposals.items():
        if len(sources) == 1:
            new_elves.remove(sources[0])
            new_elves.add(dest)
            moved = True

    return new_elves, moved


def solve(data: str, rounds: int = 10) -> int:
    elves = parse(data)
    for round_idx in range(rounds):
        elves, _ = step(elves, round_idx)

    min_r = min(r for r, _ in elves)
    max_r = max(r for r, _ in elves)
    min_c = min(c for _, c in elves)
    max_c = max(c for _, c in elves)
    return (max_r - min_r + 1) * (max_c - min_c + 1) - len(elves)


if __name__ == "__main__":
    example = """....#..
..###.#
#...#.#
.#...##
#.###..
##.#.##
.#..#.."""
    assert solve(example) == 110, f"Expected 110, got {solve(example)}"

    data = get_data(day=23, year=2022)
    print(solve(data))
