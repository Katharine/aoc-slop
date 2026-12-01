from aocd import get_data


def solve(data: str, target: int = 150) -> int:
    containers = [int(line) for line in data.strip().splitlines() if line.strip()]
    dp = [0] * (target + 1)
    dp[0] = 1
    for c in containers:
        for s in range(target, c - 1, -1):
            dp[s] += dp[s - c]
    return dp[target]


if __name__ == "__main__":
    example = "20\n15\n10\n5\n5"
    assert solve(example, target=25) == 4, f"Expected 4, got {solve(example, target=25)}"

    data = get_data(day=17, year=2015)
    print(solve(data, target=150))
