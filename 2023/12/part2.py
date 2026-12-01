from functools import cache
from aocd import get_data


def count_arrangements(pattern: str, groups: tuple[int, ...]) -> int:
    n = len(pattern)
    k = len(groups)

    @cache
    def dp(i: int, g_idx: int) -> int:
        if g_idx == k:
            return 0 if "#" in pattern[i:] else 1
        if i >= n:
            return 0

        total = 0
        ch = pattern[i]
        if ch in ".?":
            total += dp(i + 1, g_idx)
        if ch in "#?":
            g = groups[g_idx]
            end = i + g
            if end <= n and "." not in pattern[i:end] and (end == n or pattern[end] != "#"):
                total += dp(end + 1, g_idx + 1)
        return total

    return dp(0, 0)


def unfold(pattern: str, groups: tuple[int, ...], copies: int = 5) -> tuple[str, tuple[int, ...]]:
    return "?".join([pattern] * copies), groups * copies


def solve(data: str) -> int:
    total = 0
    for line in data.splitlines():
        if not line.strip():
            continue
        pattern, raw_groups = line.split()
        groups = tuple(int(x) for x in raw_groups.split(","))
        unfolded_pattern, unfolded_groups = unfold(pattern, groups)
        total += count_arrangements(unfolded_pattern, unfolded_groups)
    return total


if __name__ == "__main__":
    example = """???.### 1,1,3
.??..??...?##. 1,1,3
?#?#?#?#?#?#?#? 1,3,1,6
????.#...#... 4,1,1
????.######..#####. 1,6,5
?###???????? 3,2,1"""
    expected = [1, 16384, 1, 16, 2500, 506250]
    for line, exp in zip(example.splitlines(), expected):
        p, g = line.split()
        up, ug = unfold(p, tuple(int(x) for x in g.split(",")))
        got = count_arrangements(up, ug)
        assert got == exp, f"{line}: expected {exp}, got {got}"
    assert solve(example) == 525152

    data = get_data(day=12, year=2023)
    print(solve(data))
