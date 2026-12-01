import re
from aocd import get_data

LINE_RE = re.compile(
    r"^(\w+) can fly (\d+) km/s for (\d+) seconds, but then must rest for (\d+) seconds\.$"
)


def parse(data: str) -> list[tuple[str, int, int, int]]:
    reindeer = []
    for line in data.strip().splitlines():
        m = LINE_RE.match(line.strip())
        if not m:
            raise ValueError(f"Unrecognized line: {line!r}")
        name, speed, fly, rest = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4))
        reindeer.append((name, speed, fly, rest))
    return reindeer


def simulate_points(data: str, total_time: int = 2503) -> dict[str, int]:
    reindeer = parse(data)
    distances = {name: 0 for name, _, _, _ in reindeer}
    points = {name: 0 for name, _, _, _ in reindeer}

    for t in range(total_time):
        for name, speed, fly, rest in reindeer:
            if t % (fly + rest) < fly:
                distances[name] += speed
        lead = max(distances.values())
        for name, dist in distances.items():
            if dist == lead:
                points[name] += 1

    return points


def solve(data: str, total_time: int = 2503) -> int:
    return max(simulate_points(data, total_time).values())


if __name__ == "__main__":
    example = """\
Comet can fly 14 km/s for 10 seconds, but then must rest for 127 seconds.
Dancer can fly 16 km/s for 11 seconds, but then must rest for 162 seconds.
"""
    assert simulate_points(example, 140) == {"Comet": 1, "Dancer": 139}
    assert simulate_points(example, 1000) == {"Comet": 312, "Dancer": 689}
    assert solve(example, 1000) == 689

    data = get_data(day=14, year=2015)
    print(solve(data, 2503))
