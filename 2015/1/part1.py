from aocd import get_data


def solve(data: str) -> int:
    return data.count("(") - data.count(")")


def main() -> None:
    examples = [
        ("(())", 0),
        ("()()", 0),
        ("(((", 3),
        ("(()(()(", 3),
        ("))(((((", 3),
        ("())", -1),
        ("))(", -1),
        (")))", -3),
        (")())())", -3),
    ]
    for s, expected in examples:
        got = solve(s)
        assert got == expected, f"Failed for {s!r}: expected {expected}, got {got}"

    data = get_data(day=1, year=2015)
    assert set(data) <= {"(", ")"}, f"Unexpected chars: {set(data) - {'(', ')'}}"
    print(solve(data))


if __name__ == "__main__":
    main()
