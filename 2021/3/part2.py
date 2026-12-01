from aocd import get_data

EXAMPLE = """\
00100
11110
10110
10111
10101
01111
00111
11100
10000
11001
00010
01010"""


def filter_rating(lines: list[str], keep_most_common: bool) -> int:
    candidates = list(lines)
    width = len(candidates[0])
    for i in range(width):
        if len(candidates) == 1:
            break
        ones = sum(1 for line in candidates if line[i] == "1")
        zeros = len(candidates) - ones
        if keep_most_common:
            target = "1" if ones >= zeros else "0"
        else:
            target = "0" if zeros <= ones else "1"
        candidates = [line for line in candidates if line[i] == target]
    assert len(candidates) == 1, f"Expected 1 candidate, got {len(candidates)}"
    return int(candidates[0], 2)


def solve(data: str) -> int:
    lines = [line.strip() for line in data.splitlines() if line.strip()]
    oxygen = filter_rating(lines, keep_most_common=True)
    co2 = filter_rating(lines, keep_most_common=False)
    return oxygen * co2


if __name__ == "__main__":
    example_lines = [line.strip() for line in EXAMPLE.splitlines() if line.strip()]
    assert filter_rating(example_lines, True) == 23
    assert filter_rating(example_lines, False) == 10
    assert solve(EXAMPLE) == 230
    print(solve(get_data(day=3, year=2021)))
