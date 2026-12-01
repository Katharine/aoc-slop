from aocd import get_data


def is_nice(s: str) -> bool:
    has_pair = any(s[i : i + 2] in s[i + 2 :] for i in range(len(s) - 1))
    has_repeat = any(a == b for a, b in zip(s, s[2:]))
    return has_pair and has_repeat


def solve(data: str) -> int:
    return sum(is_nice(line) for line in data.splitlines() if line)


if __name__ == "__main__":
    assert is_nice("qjhvhtzxzqqjkmpb")
    assert is_nice("xxyxx")
    assert not is_nice("uurcxstgmygtbstg")
    assert not is_nice("ieodomkazucvgmuy")
    assert not is_nice("aaa")
    assert is_nice("aaaa")

    data = get_data(day=5, year=2015)
    print(solve(data))
