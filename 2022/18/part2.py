from collections import deque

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
    xs = [c[0] for c in cubes]
    ys = [c[1] for c in cubes]
    zs = [c[2] for c in cubes]

    min_x, max_x = min(xs) - 1, max(xs) + 1
    min_y, max_y = min(ys) - 1, max(ys) + 1
    min_z, max_z = min(zs) - 1, max(zs) + 1

    start = (min_x, min_y, min_z)
    visited = {start}
    queue = deque([start])
    area = 0

    while queue:
        x, y, z = queue.popleft()
        for dx, dy, dz in NEIGHBORS:
            nx, ny, nz = x + dx, y + dy, z + dz
            if not (min_x <= nx <= max_x and min_y <= ny <= max_y and min_z <= nz <= max_z):
                continue
            nxt = (nx, ny, nz)
            if nxt in cubes:
                area += 1
            elif nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)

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
    assert solve(EXAMPLE) == 58
    data = get_data(day=18, year=2022)
    print(solve(data))
