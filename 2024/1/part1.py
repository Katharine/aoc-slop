from aocd import get_data


def solve(data: str) -> int:
    left: list[int] = []
    right: list[int] = []
    for line in data.splitlines():
        if not line.strip():
            continue
        a, b = map(int, line.split())
        left.append(a)
        right.append(b)
    left.sort()
    right.sort()
    return sum(abs(a - b) for a, b in zip(left, right))


if __name__ == "__main__":
    example = """3   4
4   3
2   5
1   3
3   9
3   3"""
    assert solve(example) == 11
    data = get_data(day=1, year=2024)
    print(solve(data))
