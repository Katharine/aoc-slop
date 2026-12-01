from aocd import get_data


def solve(data: str) -> int:
    total = 0
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        a, b, c = sorted(int(x) for x in line.split("x"))
        total += 2 * (a + b) + a * b * c
    return total


if __name__ == "__main__":
    assert solve("2x3x4") == 34
    assert solve("1x1x10") == 14
    assert solve("2x3x4\n1x1x10") == 48

    data = get_data(day=2, year=2015)
    print(solve(data))
