from aocd import get_data


def react(polymer: str) -> str:
    stack: list[str] = []
    for ch in polymer:
        if stack and stack[-1] != ch and stack[-1].lower() == ch.lower():
            stack.pop()
        else:
            stack.append(ch)
    return "".join(stack)


def solve(data: str) -> int:
    return len(react(data.strip()))


def main() -> None:
    assert react("aA") == ""
    assert react("abBA") == ""
    assert react("abAB") == "abAB"
    assert react("aabAAB") == "aabAAB"
    assert react("dabAcCaCBAcCcaDA") == "dabCBAcaDA"
    assert solve("dabAcCaCBAcCcaDA") == 10

    data = get_data(day=5, year=2018)
    print(solve(data))


if __name__ == "__main__":
    main()
