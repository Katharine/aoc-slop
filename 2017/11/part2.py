from aocd import get_data

DIRS = {
    "n": (0, 1, -1),
    "s": (0, -1, 1),
    "ne": (1, 0, -1),
    "sw": (-1, 0, 1),
    "se": (1, -1, 0),
    "nw": (-1, 1, 0),
}


def hex_distance(x: int, y: int, z: int) -> int:
    return max(abs(x), abs(y), abs(z))


def solve(data: str) -> int:
    x = y = z = 0
    furthest = 0
    for step in data.strip().split(","):
        if not step:
            continue
        dx, dy, dz = DIRS[step]
        x += dx
        y += dy
        z += dz
        dist = hex_distance(x, y, z)
        if dist > furthest:
            furthest = dist
    return furthest


if __name__ == "__main__":
    assert solve("ne,ne,ne") == 3
    assert solve("ne,ne,sw,sw") == 2
    assert solve("ne,ne,s,s") == 2
    assert solve("se,sw,se,sw,sw") == 3

    data = get_data(day=11, year=2017)
    print(solve(data))
