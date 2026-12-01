from aocd import get_data

from part1 import next_password


def solve(data: str) -> str:
    return next_password(next_password(data.strip()))


if __name__ == "__main__":
    assert next_password("abcdefgh") == "abcdffaa"
    assert next_password("ghijklmn") == "ghjaabcc"

    data = get_data(day=11, year=2015)
    print(solve(data))
