from itertools import groupby

from aocd import get_data


def look_and_say(s: str) -> str:
    return "".join(f"{len(list(g))}{k}" for k, g in groupby(s))


def solve(data: str, steps: int = 50) -> int:
    s = data.strip()
    for _ in range(steps):
        s = look_and_say(s)
    return len(s)


if __name__ == "__main__":
    assert look_and_say("1") == "11"
    assert look_and_say("11") == "21"
    assert look_and_say("21") == "1211"
    assert look_and_say("1211") == "111221"
    assert look_and_say("111221") == "312211"
    assert look_and_say("211") == "1221"
    assert solve("1", 5) == len("312211")

    data = get_data(day=10, year=2015)
    print(solve(data, 50))
