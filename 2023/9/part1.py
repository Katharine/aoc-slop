from aocd import get_data


def extrapolate_next(seq: list[int]) -> int:
    total = 0
    while any(seq):
        total += seq[-1]
        seq = [b - a for a, b in zip(seq, seq[1:])]
    return total


def solve(data: str) -> int:
    return sum(
        extrapolate_next([int(x) for x in line.split()])
        for line in data.splitlines()
        if line.strip()
    )


if __name__ == "__main__":
    example = """\
0 3 6 9 12 15
1 3 6 10 15 21
10 13 16 21 30 45
"""
    assert extrapolate_next([0, 3, 6, 9, 12, 15]) == 18
    assert extrapolate_next([1, 3, 6, 10, 15, 21]) == 28
    assert extrapolate_next([10, 13, 16, 21, 30, 45]) == 68
    assert solve(example) == 114

    data = get_data(day=9, year=2023)
    print(solve(data))
