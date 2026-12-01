from collections import Counter

from aocd import get_data


def is_valid(n: int) -> bool:
    s = str(n)
    if len(s) != 6:
        return False
    if any(b < a for a, b in zip(s, s[1:])):
        return False
    return 2 in Counter(s).values()


def solve(data: str) -> int:
    lo, hi = map(int, data.strip().split("-"))
    return sum(1 for n in range(lo, hi + 1) if is_valid(n))


if __name__ == "__main__":
    assert is_valid(112233) is True
    assert is_valid(123444) is False
    assert is_valid(111122) is True
    assert is_valid(111111) is False
    assert is_valid(223450) is False
    assert is_valid(123789) is False
    print(solve(get_data(day=4, year=2019)))
