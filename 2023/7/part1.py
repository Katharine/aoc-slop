from collections import Counter
from aocd import get_data

CARD_ORDER = "23456789TJQKA"
CARD_RANK = {c: i for i, c in enumerate(CARD_ORDER)}


def hand_key(hand: str) -> tuple[tuple[int, ...], tuple[int, ...]]:
    counts = tuple(sorted(Counter(hand).values(), reverse=True))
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
    assert solve(EXAMPLE) == 6440, f"Expected 6440, got {solve(EXAMPLE)}"
    # Extra tie-breaker checks from prose
    assert hand_key("33332") > hand_key("2AAAA")
    assert hand_key("77888") > hand_key("77788")
    data = get_data(day=7, year=2023)
    print(solve(data))
