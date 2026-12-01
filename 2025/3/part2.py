from aocd import get_data


def max_bank_joltage(bank: str, k: int = 12) -> int:
    s = bank.strip()
    to_drop = len(s) - k
    stack: list[str] = []
    for ch in s:
        while to_drop > 0 and stack and stack[-1] < ch:
            stack.pop()
            to_drop -= 1
        stack.append(ch)
    return int("".join(stack[:k]))


def solve(data: str, k: int = 12) -> int:
    return sum(max_bank_joltage(line, k) for line in data.splitlines() if line.strip())


if __name__ == "__main__":
    example = """\
987654321111111
811111111111119
234234234234278
818181911112111
"""
    assert max_bank_joltage("987654321111111", 12) == 987654321111
    assert max_bank_joltage("811111111111119", 12) == 811111111119
    assert max_bank_joltage("234234234234278", 12) == 434234234278
    assert max_bank_joltage("818181911112111", 12) == 888911112111
    assert solve(example, 12) == 3121910778619
    assert solve(example, 2) == 357

    data = get_data(day=3, year=2025)
    assert solve(data, 2) == 17359
    print(solve(data, 12))
