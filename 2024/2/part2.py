from aocd import get_data


def is_safe(levels: list[int]) -> bool:
    diffs = [b - a for a, b in zip(levels, levels[1:])]
    return all(1 <= d <= 3 for d in diffs) or all(-3 <= d <= -1 for d in diffs)


def is_safe_with_dampener(levels: list[int]) -> bool:
    if is_safe(levels):
        return True
    return any(is_safe(levels[:i] + levels[i + 1 :]) for i in range(len(levels)))


def solve(data: str) -> int:
    count = 0
    for line in data.splitlines():
        if not line.strip():
            continue
        levels = [int(x) for x in line.split()]
        if is_safe_with_dampener(levels):
            count += 1
    return count


EXAMPLE = """\
7 6 4 2 1
1 2 7 8 9
9 7 6 2 1
1 3 2 4 5
8 6 4 4 1
1 3 6 7 9
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 4
    data = get_data(day=2, year=2024)
    print(solve(data))
