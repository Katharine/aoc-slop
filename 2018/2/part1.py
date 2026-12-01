from collections import Counter
from aocd import get_data


def solve(data: str) -> int:
    twos = 0
    threes = 0
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        counts = set(Counter(line).values())
        if 2 in counts:
            twos += 1
        if 3 in counts:
            threes += 1
    return twos * threes


if __name__ == "__main__":
    example = "\n".join([
        "abcdef",
        "bababc",
        "abbcde",
        "abcccd",
        "aabcdd",
        "abcdee",
        "ababab",
    ])
    assert solve(example) == 12, f"Expected 12, got {solve(example)}"

    data = get_data(day=2, year=2018)
    print(solve(data))
