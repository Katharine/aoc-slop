from aocd import get_data


def parse_rocks(data: str) -> tuple[set[tuple[int, int]], int]:
    blocked: set[tuple[int, int]] = set()
    max_y = 0
    for line in data.splitlines():
        if not line.strip():
            continue
        points = [tuple(map(int, p.split(","))) for p in line.split(" -> ")]
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            if x1 == x2:
                for y in range(min(y1, y2), max(y1, y2) + 1):
                    blocked.add((x1, y))
            else:
                assert y1 == y2
                for x in range(min(x1, x2), max(x1, x2) + 1):
                    blocked.add((x, y1))
            max_y = max(max_y, y1, y2)
    return blocked, max_y


def solve(data: str) -> int:
    blocked, max_y = parse_rocks(data)
    floor_y = max_y + 2
    sand_count = 0
    path = [(500, 0)]

    while path:
        x, y = path[-1]
        if y + 1 < floor_y:
            if (x, y + 1) not in blocked:
                path.append((x, y + 1))
                continue
            if (x - 1, y + 1) not in blocked:
                path.append((x - 1, y + 1))
                continue
            if (x + 1, y + 1) not in blocked:
                path.append((x + 1, y + 1))
                continue
        blocked.add((x, y))
        path.pop()
        sand_count += 1

    return sand_count


EXAMPLE = """\
498,4 -> 498,6 -> 496,6
503,4 -> 502,4 -> 502,9 -> 494,9
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 93, f"Expected 93, got {solve(EXAMPLE)}"
    data = get_data(day=14, year=2022)
    print(solve(data))
