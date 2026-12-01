from aocd import get_data

VOWELS = set("aeiou")
FORBIDDEN = ("ab", "cd", "pq", "xy")


def is_nice(s: str) -> bool:
    if sum(c in VOWELS for c in s) < 3:
        return False
    if not any(a == b for a, b in zip(s, s[1:])):
        return False
    if any(bad in s for bad in FORBIDDEN):
        return False
    return True


def solve(data: str) -> int:
    return sum(is_nice(line) for line in data.splitlines() if line)


if __name__ == "__main__":
    assert is_nice("ugknbfddgicrmopn")
    assert is_nice("aaa")
    assert not is_nice("jchzalrnumimnmhp")
    assert not is_nice("haegwjzuvuyypxyu")
    assert not is_nice("dvszwmarrgswjxmb")

    data = get_data(day=5, year=2015)
    print(solve(data))
