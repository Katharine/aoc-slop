from aocd import get_data


def solve(data: str, target: int = 30_000_000) -> int:
    starting = [int(x) for x in data.strip().split(",")]
    if target <= len(starting):
        return starting[target - 1]

    size = max(target, max(starting) + 1)
    last_seen = [0] * size
    for i, num in enumerate(starting[:-1], start=1):
        last_seen[num] = i

    last = starting[-1]
    for turn in range(len(starting), target):
        prev = last_seen[last]
        last_seen[last] = turn
        last = turn - prev if prev else 0
    return last


if __name__ == "__main__":
    assert solve("0,3,6", 30_000_000) == 175594
    assert solve("1,3,2", 30_000_000) == 2578
    assert solve("2,1,3", 30_000_000) == 3544142

    data = get_data(day=15, year=2020)
    print(solve(data, 30_000_000))
