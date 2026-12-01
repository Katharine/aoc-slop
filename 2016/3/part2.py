from aocd import get_data


def is_valid_triangle(a: int, b: int, c: int) -> bool:
    return a + b > c and a + c > b and b + c > a


def solve(data: str) -> int:
    rows = [list(map(int, line.split())) for line in data.splitlines() if line.strip()]
    assert len(rows) % 3 == 0
    count = 0
    for i in range(0, len(rows), 3):
        for col in range(3):
            if is_valid_triangle(rows[i][col], rows[i + 1][col], rows[i + 2][col]):
                count += 1
    return count


if __name__ == "__main__":
    example = """101 301 501
102 302 502
103 303 503
201 401 601
202 402 602
203 403 603"""
    assert solve(example) == 6
    assert solve("5 3 10\n10 4 10\n25 5 20") == 1
    data = get_data(day=3, year=2016)
    print(solve(data))
