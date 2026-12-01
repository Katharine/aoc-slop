from aocd import get_data


def is_valid(line: str) -> bool:
    words = [tuple(sorted(w)) for w in line.split()]
    return len(words) == len(set(words))


def solve(data: str) -> int:
    return sum(is_valid(line) for line in data.splitlines() if line.strip())


if __name__ == "__main__":
    assert is_valid("abcde fghij")
    assert not is_valid("abcde xyz ecdab")
    assert is_valid("a ab abc abd abf abj")
    assert is_valid("iiii oiii ooii oooi oooo")
    assert not is_valid("oiii ioii iioi iiio")
    data = get_data(day=4, year=2017)
    print(solve(data))
