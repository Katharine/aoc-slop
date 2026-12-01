from aocd import get_data


def is_valid(line: str) -> bool:
    words = line.split()
    return len(words) == len(set(words))


def solve(data: str) -> int:
    return sum(is_valid(line) for line in data.splitlines() if line.strip())


if __name__ == "__main__":
    assert is_valid("aa bb cc dd ee")
    assert not is_valid("aa bb cc dd aa")
    assert is_valid("aa bb cc dd aaa")
    data = get_data(day=4, year=2017)
    print(solve(data))
