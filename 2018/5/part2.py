from aocd import get_data


def react(polymer: str, skip: str | None = None) -> str:
    skip_upper = skip.upper() if skip else None
    stack: list[str] = []
    for ch in polymer:
        if skip is not None and (ch == skip or ch == skip_upper):
            continue
        if stack and stack[-1] != ch and stack[-1].lower() == ch.lower():
            stack.pop()
        else:
            stack.append(ch)
    return "".join(stack)


def solve(data: str) -> int:
    # Pre-reacting is exact because deleting a unit type (generator and its inverse)
    # is a homomorphism on the free group.
    reduced = react(data.strip())
    unit_types = {ch.lower() for ch in reduced}
    return min(len(react(reduced, skip=unit)) for unit in unit_types)


def main() -> None:
    example = "dabAcCaCBAcCcaDA"
    assert react(example, skip="a") == "dbCBcD"
    assert react(example, skip="b") == "daCAcaDA"
    assert react(example, skip="c") == "daDA"
    assert react(example, skip="d") == "abCBAc"
    assert solve(example) == 4

    data = get_data(day=5, year=2018)
    print(solve(data))


if __name__ == "__main__":
    main()
