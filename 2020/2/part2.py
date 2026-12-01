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
        pos1, pos2, char, password = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)
        c1 = password[pos1 - 1] == char
        c2 = password[pos2 - 1] == char
        if c1 != c2:
            valid += 1
    return valid


if __name__ == "__main__":
    example = """\
1-3 a: abcde
1-3 b: cdefg
2-9 c: ccccccccc
"""
    assert solve(example) == 1
    data = get_data(day=2, year=2020)
    print(solve(data))
