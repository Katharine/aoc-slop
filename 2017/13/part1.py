from aocd import get_data


def parse(data: str) -> list[tuple[int, int]]:
    layers = []
    for line in data.strip().splitlines():
        depth_s, range_s = line.split(":")
        layers.append((int(depth_s.strip()), int(range_s.strip())))
    return layers


def solve(data: str) -> int:
    total = 0
    for depth, rng in parse(data):
        period = 1 if rng == 1 else 2 * (rng - 1)
        if depth % period == 0:
            total += depth * rng
    return total


EXAMPLE = """\
0: 3
1: 2
4: 4
6: 4
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 24
    data = get_data(day=13, year=2017)
    print(solve(data))
