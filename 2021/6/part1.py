from aocd import get_data


def solve(data: str, days: int = 80) -> int:
    counts = [0] * 9
    for token in data.strip().split(","):
        if token:
            counts[int(token)] += 1

    for _ in range(days):
        spawning = counts[0]
        counts = counts[1:] + [spawning]
        counts[6] += spawning

    return sum(counts)


if __name__ == "__main__":
    example = "3,4,3,1,2"
    assert solve(example, 18) == 26
    assert solve(example, 80) == 5934

    data = get_data(day=6, year=2021)
    print(solve(data, 80))
