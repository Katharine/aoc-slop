from aocd import get_data


def parse(data: str) -> tuple[list[str], list[str]]:
    patterns_str, designs_str = data.strip().split("\n\n")
    patterns = [p.strip() for p in patterns_str.split(",")]
    designs = [line.strip() for line in designs_str.splitlines() if line.strip()]
    return patterns, designs


def is_possible(design: str, patterns: set[str], max_len: int) -> bool:
    n = len(design)
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for length in range(1, min(i, max_len) + 1):
            if dp[i - length] and design[i - length : i] in patterns:
                dp[i] = True
                break
    return dp[n]


def solve(data: str) -> int:
    patterns_list, designs = parse(data)
    patterns = set(patterns_list)
    max_len = max(len(p) for p in patterns)
    return sum(1 for d in designs if is_possible(d, patterns, max_len))


if __name__ == "__main__":
    example = """\
r, wr, b, g, bwu, rb, gb, br

brwrr
bggr
gbbr
rrbgbr
ubwu
bwurrg
brgr
bbrgwb
"""
    assert solve(example) == 6
    data = get_data(day=19, year=2024)
    print(solve(data))
