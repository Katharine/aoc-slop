from aocd import get_data


def solve(data: str) -> int:
    groups = data.strip().split("\n\n")
    return sum(len(set(group.replace("\n", ""))) for group in groups)


if __name__ == "__main__":
    ex1 = "abcx\nabcy\nabcz"
    assert solve(ex1) == 6

    ex2 = "abc\n\na\nb\nc\n\nab\nac\n\na\na\na\na\n\nb"
    assert solve(ex2) == 11

    data = get_data(day=6, year=2020)
    print(solve(data))
