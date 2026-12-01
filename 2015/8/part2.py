import json
from aocd import get_data


def encode(literal: str) -> str:
    escaped = literal.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def solve(data: str) -> int:
    total = 0
    for line in data.splitlines():
        s = line.strip()
        if not s:
            continue
        encoded = encode(s)
        assert encoded == json.dumps(s), f"Mismatch for {s!r}: {encoded!r} != {json.dumps(s)!r}"
        total += len(encoded) - len(s)
    return total


if __name__ == "__main__":
    assert encode('""') == r'"\"\""'
    assert encode('"abc"') == r'"\"abc\""'
    assert encode(r'"aaa\"aaa"') == r'"\"aaa\\\"aaa\""'
    assert encode(r'"\x27"') == r'"\"\\x27\""'

    example = "\n".join([
        '""',
        '"abc"',
        r'"aaa\"aaa"',
        r'"\x27"',
    ])
    assert solve(example) == 19

    data = get_data(day=8, year=2015)
    print(solve(data))
