from collections import Counter
from functools import cache
from itertools import product

from aocd import get_data

ROLL_COUNTS = tuple(Counter(sum(rolls) for rolls in product((1, 2, 3), repeat=3)).items())


def parse(text: str) -> tuple[int, int]:
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    p1 = int(lines[0].split(": ")[1])
    p2 = int(lines[1].split(": ")[1])
    return p1, p2


@cache
def count_wins(p1: int, s1: int, p2: int, s2: int) -> tuple[int, int]:
    if s2 >= 21:
        return 0, 1

    w1_total = 0
    w2_total = 0
    for roll_sum, freq in ROLL_COUNTS:
        next_p1 = (p1 - 1 + roll_sum) % 10 + 1
        next_s1 = s1 + next_p1
        w2, w1 = count_wins(p2, s2, next_p1, next_s1)
        w1_total += freq * w1
        w2_total += freq * w2

    return w1_total, w2_total


def solve(text: str) -> int:
    p1, p2 = parse(text)
    return max(count_wins(p1, 0, p2, 0))


if __name__ == "__main__":
    example = """Player 1 starting position: 4
Player 2 starting position: 8"""
    ex_wins = count_wins(*parse(example)[0:1], 0, *parse(example)[1:2], 0)
    assert ex_wins == (444356092776315, 341960390180808), f"Unexpected example wins: {ex_wins}"
    assert solve(example) == 444356092776315

    data = get_data(day=21, year=2021)
    print(solve(data))
