from collections import Counter
from aocd import get_data


def build_neighbors() -> dict[tuple[int, int], list[tuple[int, int, int]]]:
    neighbors: dict[tuple[int, int], list[tuple[int, int, int]]] = {}
    for r in range(5):
        for c in range(5):
            if (r, c) == (2, 2):
                continue
            adj: list[tuple[int, int, int]] = []
            # Up
            if r == 0:
                adj.append((-1, 1, 2))
            elif (r, c) == (3, 2):
                for nc in range(5):
                    adj.append((1, 4, nc))
            else:
                adj.append((0, r - 1, c))
            # Down
            if r == 4:
                adj.append((-1, 3, 2))
            elif (r, c) == (1, 2):
                for nc in range(5):
                    adj.append((1, 0, nc))
            else:
                adj.append((0, r + 1, c))
            # Left
            if c == 0:
                adj.append((-1, 2, 1))
            elif (r, c) == (2, 3):
                for nr in range(5):
                    adj.append((1, nr, 4))
            else:
                adj.append((0, r, c - 1))
            # Right
            if c == 4:
                adj.append((-1, 2, 3))
            elif (r, c) == (2, 1):
                for nr in range(5):
                    adj.append((1, nr, 0))
            else:
                adj.append((0, r, c + 1))
            neighbors[(r, c)] = adj

    # Verify adjacency symmetry
    for (r, c), adj in neighbors.items():
        for dd, nr, nc in adj:
            assert (-dd, r, c) in neighbors[(nr, nc)]
    return neighbors


NEIGHBORS = build_neighbors()


def parse_bugs(text: str) -> set[tuple[int, int, int]]:
    bugs: set[tuple[int, int, int]] = set()
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch == "#" and (r, c) != (2, 2):
                bugs.add((0, r, c))
    return bugs


def step(bugs: set[tuple[int, int, int]]) -> set[tuple[int, int, int]]:
    counts: Counter[tuple[int, int, int]] = Counter()
    for d, r, c in bugs:
        for dd, nr, nc in NEIGHBORS[(r, c)]:
            counts[(d + dd, nr, nc)] += 1
    nxt: set[tuple[int, int, int]] = set()
    for pos, cnt in counts.items():
        if pos in bugs:
            if cnt == 1:
                nxt.add(pos)
        else:
            if cnt in (1, 2):
                nxt.add(pos)
    return nxt


def solve(text: str, minutes: int = 200) -> int:
    bugs = parse_bugs(text)
    for _ in range(minutes):
        bugs = step(bugs)
    return len(bugs)


if __name__ == "__main__":
    example = """\
....#
#..#.
#.?##
..#..
#....
"""
    assert solve(example, minutes=10) == 99

    data = get_data(day=24, year=2019)
    print(solve(data, minutes=200))
