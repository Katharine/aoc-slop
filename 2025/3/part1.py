from aocd import get_data


def max_bank_joltage(bank: str) -> int:
    digits = [int(ch) for ch in bank.strip()]
    max_left = digits[0]
    best = 0
    for d in digits[1:]:
        val = max_left * 10 + d
        if val > best:
            best = val
        if d > max_left:
            max_left = d
    return best


def solve(data: str) -> int:
    return sum(max_bank_joltage(line) for line in data.splitlines() if line.strip())


if __name__ == "__main__":
    example = """\
987654321111111
811111111111119
234234234234278
818181911112111
"""
    assert max_bank_joltage("987654321111111") == 98
    assert max_bank_joltage("811111111111119") == 89
    assert max_bank_joltage("234234234234278") == 78
    assert max_bank_joltage("818181911112111") == 92
    assert solve(example) == 357

    data = get_data(day=3, year=2025)
    print(solve(data))
