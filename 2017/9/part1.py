from aocd import get_data


def solve(stream: str) -> int:
    total_score = 0
    depth = 0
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
            if ch == "{":
                depth += 1
                total_score += depth
            elif ch == "}":
                depth -= 1
            elif ch == "<":
                in_garbage = True
        i += 1
    assert depth == 0 and not in_garbage
    return total_score


def main() -> None:
    examples = [
        ("{}", 1),
        ("{{{}}}", 6),
        ("{{},{}}", 5),
        ("{{{},{},{{}}}}", 16),
        ("{<a>,<a>,<a>,<a>}", 1),
        ("{{<ab>},{<ab>},{<ab>},{<ab>}}", 9),
        ("{{<!!>},{<!!>},{<!!>},{<!!>}}", 9),
        ("{{<a!>},{<a!>},{<a!>},{<ab>}}", 3),
    ]
    for s, expected in examples:
        got = solve(s)
        assert got == expected, f"{s}: expected {expected}, got {got}"

    data = get_data(day=9, year=2017)
    print(solve(data))


if __name__ == "__main__":
    main()
