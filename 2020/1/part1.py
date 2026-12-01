from aocd import get_data

EXAMPLE = """\
1721
979
366
299
675
1456
"""


def solve(data: str) -> int:
    seen: set[int] = set()
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        x = int(line)
        complement = 2020 - x
        if complement in seen:
            return x * complement
        seen.add(x)
    raise ValueError("No two entries sum to 2020")


if __name__ == "__main__":
    assert solve(EXAMPLE) == 514579
    data = get_data(day=1, year=2020)
    print(solve(data))
