from aocd import get_data


def solve(data: str, target: int = 150) -> int:
    containers = [int(line) for line in data.strip().splitlines() if line.strip()]
    n = len(containers)
    dp = [[0] * (target + 1) for _ in range(n + 1)]
    dp[0][0] = 1
    for i, c in enumerate(containers, start=1):
        for k in range(i, 0, -1):
            for s in range(target, c - 1, -1):
                dp[k][s] += dp[k - 1][s - c]
    for k in range(1, n + 1):
        if dp[k][target] > 0:
            return dp[k][target]
    return 0


if __name__ == "__main__":
    example = "20\n15\n10\n5\n5"
    assert solve(example, target=25) == 3, f"Expected 3, got {solve(example, target=25)}"

    data = get_data(day=17, year=2015)
    print(solve(data, target=150))
