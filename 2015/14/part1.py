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


def distance_after(speed: int, fly: int, rest: int, total_time: int) -> int:
    cycles, rem = divmod(total_time, fly + rest)
    flying_seconds = cycles * fly + min(rem, fly)
    return flying_seconds * speed


def solve(data: str, total_time: int = 2503) -> int:
    reindeer = parse(data)
    return max(distance_after(speed, fly, rest, total_time) for _, speed, fly, rest in reindeer)


if __name__ == "__main__":
    example = """\
Comet can fly 14 km/s for 10 seconds, but then must rest for 127 seconds.
Dancer can fly 16 km/s for 11 seconds, but then must rest for 162 seconds.
"""
    assert distance_after(14, 10, 127, 1) == 14
    assert distance_after(16, 11, 162, 1) == 16
    assert distance_after(14, 10, 127, 10) == 140
    assert distance_after(16, 11, 162, 10) == 160
    assert distance_after(14, 10, 127, 11) == 140
    assert distance_after(16, 11, 162, 11) == 176
    assert distance_after(14, 10, 127, 1000) == 1120
    assert distance_after(16, 11, 162, 1000) == 1056
    assert solve(example, 1000) == 1120

    data = get_data(day=14, year=2015)
    print(solve(data, 2503))
