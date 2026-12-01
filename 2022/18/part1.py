from aocd import get_data

NEIGHBORS = (
    (1, 0, 0),
    (-1, 0, 0),
    (0, 1, 0),
    (0, -1, 0),
    (0, 0, 1),
    (0, 0, -1),
)


def parse(data: str) -> set[tuple[int, int, int]]:
    cubes = set()
    for line in data.strip().splitlines():
        x, y, z = map(int, line.split(","))
        cubes.add((x, y, z))
    return cubes


def solve(data: str) -> int:
    cubes = parse(data)
    area = 0
    for x, y, z in cubes:
        for dx, dy, dz in NEIGHBORS:
            if (x + dx, y + dy, z + dz) not in cubes:
                area += 1
    return area


EXAMPLE_SMALL = """1,1,1
2,1,1
"""

EXAMPLE = """2,2,2
1,2,2
3,2,2
2,1,2
2,3,2
2,2,1
2,2,3
2,2,4
2,2,6
1,2,5
3,2,5
2,1,5
2,3,5
"""

if __name__ == "__main__":
    assert solve(EXAMPLE_SMALL) == 10
    assert solve(EXAMPLE) == 64
    data = get_data(day=18, year=2022)
    lines = data.strip().splitlines()
    assert len(lines) == len(parse(data)), "duplicate cubes detected"
    print(solve(data))
