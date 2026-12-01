from aocd import get_data


def solve(data: str) -> int:
    floor = 0
    for pos, ch in enumerate(data, start=1):
        if ch == "(":
            floor += 1
        elif ch == ")":
            floor -= 1
        else:
            raise ValueError(f"Unexpected character {ch!r} at position {pos}")
        if floor == -1:
            return pos
    raise ValueError("Never entered basement")


def main() -> None:
    examples = [
        (")", 1),
        ("()())", 5),
    ]
    for s, expected in examples:
        got = solve(s)
        assert got == expected, f"Failed for {s!r}: expected {expected}, got {got}"

    data = get_data(day=1, year=2015)
    print(solve(data))


if __name__ == "__main__":
    main()
