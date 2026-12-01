from aocd import get_data


def solve(data: str) -> int:
    groups = data.strip().split("\n\n")
    total = 0
    for group in groups:
        people = [set(line) for line in group.splitlines()]
        total += len(set.intersection(*people))
    return total


if __name__ == "__main__":
    ex = "abc\n\na\nb\nc\n\nab\nac\n\na\na\na\na\n\nb"
    assert solve(ex) == 6

    data = get_data(day=6, year=2020)
    print(solve(data))
