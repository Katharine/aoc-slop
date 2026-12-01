from collections import deque
from itertools import islice
from aocd import get_data


def parse(data: str) -> tuple[list[int], list[int]]:
    blocks = data.strip().split("\n\n")
    p1 = [int(x) for x in blocks[0].splitlines()[1:]]
    p2 = [int(x) for x in blocks[1].splitlines()[1:]]
    return p1, p2


def score(deck: deque[int]) -> int:
    return sum(card * (i + 1) for i, card in enumerate(reversed(deck)))


def play(p1: list[int], p2: list[int], is_subgame: bool = False) -> tuple[int, deque[int]]:
    if is_subgame:
        max1 = max(p1)
        if max1 > max(p2) and max1 > len(p1) + len(p2) - 2:
            return 1, deque()

    d1, d2 = deque(p1), deque(p2)
    seen: set[tuple[bytes, bytes]] = set()

    while d1 and d2:
        state = (bytes(d1), bytes(d2))
        if state in seen:
            return 1, d1
        seen.add(state)

        c1, c2 = d1.popleft(), d2.popleft()
        if len(d1) >= c1 and len(d2) >= c2:
            winner, _ = play(list(islice(d1, c1)), list(islice(d2, c2)), is_subgame=True)
        else:
            winner = 1 if c1 > c2 else 2

        if winner == 1:
            d1.extend((c1, c2))
        else:
            d2.extend((c2, c1))

    return (1, d1) if d1 else (2, d2)


def solve(data: str) -> int:
    p1, p2 = parse(data)
    _, winning_deck = play(p1, p2)
    return score(winning_deck)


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

INFINITE_EXAMPLE = """\
Player 1:
43
19

Player 2:
2
29
14
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 291
    p1_inf, p2_inf = parse(INFINITE_EXAMPLE)
    w_inf, _ = play(p1_inf, p2_inf)
    assert w_inf == 1
    print(solve(get_data(day=22, year=2020)))
