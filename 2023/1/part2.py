from aocd import get_data

WORDS = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
}


def line_value(line: str) -> int:
    digits: list[int] = []
    for i, ch in enumerate(line):
        if "0" <= ch <= "9":
            digits.append(int(ch))
        else:
            for word, val in WORDS.items():
                if line.startswith(word, i):
                    digits.append(val)
                    break
    return digits[0] * 10 + digits[-1]


def solve(data: str) -> int:
    return sum(line_value(line) for line in data.splitlines() if line)


EXAMPLE = """\
two1nine
eightwothree
abcone2threexyz
xtwone3four
4nineeightseven2
zoneight234
7pqrstsixteen
"""


if __name__ == "__main__":
    assert [line_value(line) for line in EXAMPLE.splitlines()] == [29, 83, 13, 24, 42, 14, 76]
    assert solve(EXAMPLE) == 281
    assert line_value("oneight") == 18
    assert line_value("twone") == 21
    assert line_value("eightwo") == 82
    data = get_data(day=1, year=2023)
    print(solve(data))
