from aocd import get_data


def solve(data: str) -> int:
    return sum(int(line.strip()) for line in data.splitlines() if line.strip())


if __name__ == "__main__":
    assert solve("+1\n-2\n+3\n+1") == 3
    assert solve("+1\n+1\n+1") == 3
    assert solve("+1\n+1\n-2") == 0
    assert solve("-1\n-2\n-3") == -6

    data = get_data(day=1, year=2018)
    print(solve(data))
