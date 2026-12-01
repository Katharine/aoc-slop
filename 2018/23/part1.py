import re
from aocd import get_data

LINE_RE = re.compile(r"pos=<(-?\d+),(-?\d+),(-?\d+)>, r=(\d+)")


def parse(data: str) -> list[tuple[int, int, int, int]]:
    bots = []
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        m = LINE_RE.fullmatch(line)
        assert m, f"Unexpected line: {line}"
        bots.append(tuple(int(g) for g in m.groups()))
    return bots


def solve(data: str) -> int:
    bots = parse(data)
    sx, sy, sz, sr = max(bots, key=lambda b: b[3])
    return sum(
        1 for x, y, z, _ in bots if abs(x - sx) + abs(y - sy) + abs(z - sz) <= sr
    )


EXAMPLE = """\
pos=<0,0,0>, r=4
pos=<1,0,0>, r=1
pos=<4,0,0>, r=3
pos=<0,2,0>, r=1
pos=<0,5,0>, r=3
pos=<0,0,3>, r=1
pos=<1,1,1>, r=1
pos=<1,1,2>, r=1
pos=<1,3,1>, r=1
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 7
    data = get_data(day=23, year=2018)
    print(solve(data))
