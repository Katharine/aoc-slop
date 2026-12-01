from aocd import get_data


def parse(data: str) -> tuple[list[str], list[str]]:
    patterns_str, designs_str = data.strip().split("\n\n")
    patterns = [p.strip() for p in patterns_str.split(",")]
    designs = [line.strip() for line in designs_str.splitlines() if line.strip()]
    return patterns, designs


def count_ways(design: str, patterns: set[str], max_len: int) -> int:
    n = len(design)
    dp = [0] * (n + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        total = 0
        for length in range(1, min(i, max_len) + 1):
            if dp[i - length] and design[i - length : i] in patterns:
                total += dp[i - length]
        dp[i] = total
    return dp[n]


def solve(data: str) -> int:
    patterns_list, designs = parse(data)
    patterns = set(patterns_list)
    assert len(patterns) == len(patterns_list), "Duplicate patterns found"
    max_len = max(len(p) for p in patterns)
    return sum(count_ways(d, patterns, max_len) for d in designs)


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
    ex_patterns_list, ex_designs = parse(example)
    ex_patterns = set(ex_patterns_list)
    ex_max = max(len(p) for p in ex_patterns)
    assert [count_ways(d, ex_patterns, ex_max) for d in ex_designs] == [2, 1, 4, 6, 0, 1, 2, 0]
    assert solve(example) == 16
    data = get_data(day=19, year=2024)
    print(solve(data))
