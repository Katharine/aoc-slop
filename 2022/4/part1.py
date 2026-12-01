from aocd import get_data


def solve(data: str) -> int:
    count = 0
    for line in data.splitlines():
        if not line.strip():
            continue
        left, right = line.split(",")
        a, b = map(int, left.split("-"))
        c, d = map(int, right.split("-"))
        if (a <= c and d <= b) or (c <= a and b <= d):
            count += 1
    return count


EXAMPLE = """\
2-4,6-8
2-3,4-5
5-7,7-9
2-8,3-7
6-6,4-6
2-6,4-8
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 2
    data = get_data(day=4, year=2022)
    print(solve(data))
