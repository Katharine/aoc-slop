from aocd import get_data


def solve(data: str) -> int:
    offsets = [int(line) for line in data.splitlines() if line.strip()]
    i = 0
    steps = 0
    n = len(offsets)
    while 0 <= i < n:
        offset = offsets[i]
        offsets[i] = offset - 1 if offset >= 3 else offset + 1
        i += offset
        steps += 1
    return steps


if __name__ == "__main__":
    example = "0\n3\n0\n1\n-3"
    assert solve(example) == 10
    data = get_data(day=5, year=2017)
    print(solve(data))
