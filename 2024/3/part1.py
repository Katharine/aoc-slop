import re
from aocd import get_data


def solve(data: str) -> int:
    return sum(
        int(x) * int(y)
        for x, y in re.findall(r"mul\((\d{1,3}),(\d{1,3})\)", data)
    )


if __name__ == "__main__":
    example = "xmul(2,4)%&mul[3,7]!@^do_not_mul(5,5)+mul(32,64]then(mul(11,8)mul(8,5))"
    assert solve(example) == 161, solve(example)
    data = get_data(day=3, year=2024)
    print(solve(data))
