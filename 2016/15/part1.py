import math
import re
from aocd import get_data

LINE_RE = re.compile(
    r"Disc #(\d+) has (\d+) positions; at time=0, it is at position (\d+)\."
)


def parse(data: str) -> list[tuple[int, int, int]]:
    discs = []
    for line in data.strip().splitlines():
        m = LINE_RE.fullmatch(line.strip())
        if not m:
            raise ValueError(f"Unexpected line: {line!r}")
        discs.append((int(m.group(1)), int(m.group(2)), int(m.group(3))))
    return discs


def solve(data: str) -> int:
    discs = parse(data)
    t = 0
    step = 1
    for disc_num, positions, start_pos in discs:
        while (start_pos + t + disc_num) % positions != 0:
            t += step
        step = math.lcm(step, positions)
    return t


if __name__ == "__main__":
    example = """\
Disc #1 has 5 positions; at time=0, it is at position 4.
Disc #2 has 2 positions; at time=0, it is at position 1.
"""
    assert solve(example) == 5, f"Expected 5, got {solve(example)}"

    data = get_data(day=15, year=2016)
    print(solve(data))
