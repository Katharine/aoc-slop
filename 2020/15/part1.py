from aocd import get_data


def solve(data: str, target: int = 2020) -> int:
    starting = [int(x) for x in data.strip().split(",")]
    if target <= len(starting):
        return starting[target - 1]
    last_seen = {num: i + 1 for i, num in enumerate(starting[:-1])}
    last = starting[-1]
    for turn in range(len(starting), target):
        prev = last_seen.get(last)
        last_seen[last] = turn
        last = 0 if prev is None else turn - prev
    return last


if __name__ == "__main__":
    assert solve("0,3,6", 10) == 0
    assert solve("0,3,6", 2020) == 436
    assert solve("1,3,2", 2020) == 1
    assert solve("2,1,3", 2020) == 10
    assert solve("1,2,3", 2020) == 27
    assert solve("2,3,1", 2020) == 78
    assert solve("3,2,1", 2020) == 438
    assert solve("3,1,2", 2020) == 1836

    data = get_data(day=15, year=2020)
    print(solve(data, 2020))
