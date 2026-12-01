from aocd import get_data


def solve(data: str) -> int:
    total = 0
    for line in data.splitlines():
        digits = [ch for ch in line if ch.isdigit()]
        if digits:
            total += int(digits[0] + digits[-1])
    return total


EXAMPLE = """\
1abc2
pqr3stu8vwx
a1b2c3d4e5f
treb7uchet
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 142
    data = get_data(day=1, year=2023)
    print(solve(data))
