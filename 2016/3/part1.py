from aocd import get_data


def is_valid_triangle(a: int, b: int, c: int) -> bool:
    return a + b > c and a + c > b and b + c > a


def solve(data: str) -> int:
    count = 0
    for line in data.splitlines():
        parts = line.split()
        if not parts:
            continue
        a, b, c = map(int, parts)
        if is_valid_triangle(a, b, c):
            count += 1
    return count


if __name__ == "__main__":
    assert solve("5 10 25") == 0
    assert solve("3 4 5\n5 10 25\n5 5 10") == 1
    data = get_data(day=3, year=2016)
    print(solve(data))
