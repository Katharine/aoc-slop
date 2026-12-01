from aocd import get_data

EXAMPLE = """\
Card 1: 41 48 83 86 17 | 83 86  6 31 17  9 48 53
Card 2: 13 32 20 16 61 | 61 30 68 82 17 32 24 19
Card 3:  1 21 53 59 44 | 69 82 63 72 16 21 14  1
Card 4: 41 92 73 84 69 | 59 84 76 51 58  5 54 83
Card 5: 87 83 26 28 32 | 88 30 70 12 93 22 82 36
Card 6: 31 18 13 56 72 | 74 77 10 23 35 67 36 11
"""


def solve(data: str) -> int:
    lines = [line for line in data.splitlines() if line.strip()]
    n = len(lines)
    copies = [1] * n
    for i, line in enumerate(lines):
        _, numbers = line.split(":", 1)
        win_str, have_str = numbers.split("|", 1)
        winning = set(win_str.split())
        matches = sum(1 for num in have_str.split() if num in winning)
        for j in range(i + 1, min(n, i + 1 + matches)):
            copies[j] += copies[i]
    return sum(copies)


if __name__ == "__main__":
    assert solve(EXAMPLE) == 30
    data = get_data(day=4, year=2023)
    print(solve(data))
