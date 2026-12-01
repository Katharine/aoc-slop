from collections import deque
from aocd import get_data


def parse(data: str) -> tuple[list[int], list[int]]:
    blocks = data.strip().split("\n\n")
    p1 = [int(x) for x in blocks[0].splitlines()[1:]]
    p2 = [int(x) for x in blocks[1].splitlines()[1:]]
    return p1, p2


def score(deck: deque[int]) -> int:
    return sum(card * (i + 1) for i, card in enumerate(reversed(deck)))


def solve(data: str) -> int:
    d1, d2 = (deque(p) for p in parse(data))
    while d1 and d2:
        c1, c2 = d1.popleft(), d2.popleft()
        if c1 > c2:
            d1.extend((c1, c2))
        else:
            d2.extend((c2, c1))
    return score(d1 or d2)


EXAMPLE = """\
Player 1:
9
2
6
3
1

Player 2:
5
8
4
7
10
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 306
    print(solve(get_data(day=22, year=2020)))
