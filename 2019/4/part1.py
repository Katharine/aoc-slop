from aocd import get_data


def is_valid(n: int) -> bool:
    s = str(n)
    if len(s) != 6:
        return False
    has_double = False
    for a, b in zip(s, s[1:]):
        if b < a:
            return False
        if a == b:
            has_double = True
    return has_double


def solve(data: str) -> int:
    lo, hi = map(int, data.strip().split("-"))
    return sum(1 for n in range(lo, hi + 1) if is_valid(n))


if __name__ == "__main__":
    assert is_valid(111111) is True
    assert is_valid(223450) is False
    assert is_valid(123789) is False
    print(solve(get_data(day=4, year=2019)))
