from aocd import get_data


def extrapolate_prev(seq: list[int]) -> int:
    firsts: list[int] = []
    while any(seq):
        firsts.append(seq[0])
        seq = [b - a for a, b in zip(seq, seq[1:])]
    val = 0
    for first in reversed(firsts):
        val = first - val
    return val


def solve(data: str) -> int:
    return sum(
        extrapolate_prev([int(x) for x in line.split()])
        for line in data.splitlines()
        if line.strip()
    )


if __name__ == "__main__":
    example = """\
0 3 6 9 12 15
1 3 6 10 15 21
10 13 16 21 30 45
"""
    assert extrapolate_prev([0, 3, 6, 9, 12, 15]) == -3
    assert extrapolate_prev([1, 3, 6, 10, 15, 21]) == 0
    assert extrapolate_prev([10, 13, 16, 21, 30, 45]) == 5
    assert solve(example) == 2

    data = get_data(day=9, year=2023)
    print(solve(data))
