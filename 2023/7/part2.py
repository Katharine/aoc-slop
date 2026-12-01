from collections import Counter
from aocd import get_data

CARD_ORDER = "J23456789TQKA"
CARD_RANK = {c: i for i, c in enumerate(CARD_ORDER)}


def hand_key(hand: str) -> tuple[tuple[int, ...], tuple[int, ...]]:
    counter = Counter(hand)
    jokers = counter.pop("J", 0)
    if not counter:
        counts = (5,)
    else:
        vals = sorted(counter.values(), reverse=True)
        vals[0] += jokers
        counts = tuple(vals)
    cards = tuple(CARD_RANK[c] for c in hand)
    return counts, cards


def solve(data: str) -> int:
    hands = []
    for line in data.strip().splitlines():
        hand, bid = line.split()
        hands.append((hand_key(hand), int(bid)))
    hands.sort(key=lambda x: x[0])
    return sum(rank * bid for rank, (_, bid) in enumerate(hands, start=1))


EXAMPLE = """\
32T3K 765
T55J5 684
KK677 28
KTJJT 220
QQQJA 483
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 5905, f"Expected 5905, got {solve(EXAMPLE)}"
    assert hand_key("JJJJJ")[0] == (5,)
    assert hand_key("QJJQ2")[0] == (4, 1)
    assert hand_key("JKKK2") < hand_key("QQQQ2")
    data = get_data(day=7, year=2023)
    print(solve(data))
