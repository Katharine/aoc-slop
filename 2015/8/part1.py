import ast
from aocd import get_data


def memory_length(literal: str) -> int:
    assert len(literal) >= 2 and literal[0] == '"' and literal[-1] == '"'
    inner = literal[1:-1]
    count = 0
    i = 0
    while i < len(inner):
        if inner[i] == "\\":
            if inner[i + 1] in ("\\", '"'):
                i += 2
            elif inner[i + 1] == "x":
                int(inner[i + 2 : i + 4], 16)
                i += 4
            else:
                raise ValueError(f"Unexpected escape sequence: {inner[i:i+2]!r} in {literal!r}")
        else:
            i += 1
        count += 1
    return count


def solve(data: str) -> int:
    total = 0
    for line in data.splitlines():
        s = line.strip()
        if not s:
            continue
        mem_len = memory_length(s)
        assert mem_len == len(ast.literal_eval(s)), f"Mismatch for {s!r}"
        total += len(s) - mem_len
    return total


if __name__ == "__main__":
    example = "\n".join([
        '""',
        '"abc"',
        r'"aaa\"aaa"',
        r'"\x27"',
    ])
    assert solve(example) == 12

    data = get_data(day=8, year=2015)
    print(solve(data))
