from aocd import get_data


def solve(stream: str) -> int:
    garbage_chars = 0
    in_garbage = False
    i = 0
    n = len(stream)
    while i < n:
        ch = stream[i]
        if in_garbage:
            if ch == "!":
                i += 2
                continue
            elif ch == ">":
                in_garbage = False
            else:
                garbage_chars += 1
        else:
            if ch == "<":
                in_garbage = True
        i += 1
    assert not in_garbage
    return garbage_chars


def main() -> None:
    examples = [
        ("<>", 0),
        ("<random characters>", 17),
        ("<<<<>", 3),
        ("<{!>}>", 2),
        ("<!!>", 0),
        ("<!!!>>", 0),
        ('<{o"i!a,<{i<a>', 10),
    ]
    for s, expected in examples:
        got = solve(s)
        assert got == expected, f"{s}: expected {expected}, got {got}"

    data = get_data(day=9, year=2017)
    print(solve(data))


if __name__ == "__main__":
    main()
