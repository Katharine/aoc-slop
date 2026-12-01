import re
from aocd import get_data


def solve(data: str) -> int:
    enabled = True
    total = 0
    for match in re.finditer(r"do\(\)|don't\(\)|mul\((\d{1,3}),(\d{1,3})\)", data):
        token = match.group(0)
        if token == "do()":
            enabled = True
        elif token == "don't()":
            enabled = False
        elif enabled:
            total += int(match.group(1)) * int(match.group(2))
    return total


if __name__ == "__main__":
    example = "xmul(2,4)&mul[3,7]!^don't()_mul(5,5)+mul(32,64](mul(11,8)undo()?mul(8,5))"
    assert solve(example) == 48, solve(example)
    data = get_data(day=3, year=2024)
    print(solve(data))
