import re
from aocd import get_data

LINE_RE = re.compile(r"^(\d+)-(\d+) ([a-z]): (\S+)$")


def solve(data: str) -> int:
    valid = 0
    for line in data.splitlines():
        if not line.strip():
            continue
        m = LINE_RE.match(line.strip())
        assert m is not None, f"Unexpected line: {line!r}"
        low, high, char, password = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)
        if low <= password.count(char) <= high:
            valid += 1
    return valid


if __name__ == "__main__":
    example = """\
1-3 a: abcde
1-3 b: cdefg
2-9 c: ccccccccc
"""
    assert solve(example) == 2
    data = get_data(day=2, year=2020)
    print(solve(data))
