import itertools
import re
from collections import defaultdict
from aocd import get_data

LINE_RE = re.compile(
    r"^(\w+) would (gain|lose) (\d+) happiness units by sitting next to (\w+)\.$"
)


def parse(text: str) -> tuple[list[str], dict[tuple[str, str], int]]:
    weights: dict[tuple[str, str], int] = defaultdict(int)
    people_set: set[str] = set()
    for line in text.strip().splitlines():
        m = LINE_RE.match(line.strip())
        if not m:
            raise ValueError(f"Unexpected line: {line!r}")
        a, sign, amount_str, b = m.groups()
        val = int(amount_str) if sign == "gain" else -int(amount_str)
        weights[(a, b)] = val
        people_set.add(a)
        people_set.add(b)
    return sorted(people_set), weights


def solve(text: str) -> int:
    people, weights = parse(text)
    if len(people) <= 1:
        return 0
    # Adding yourself with 0 happiness to/from everyone is equivalent to fixing
    # yourself at the seam of the circular table, leaving an open linear path
    # of all original guests.
    pair_weight = {
        (a, b): weights[(a, b)] + weights[(b, a)]
        for a in people
        for b in people
        if a != b
    }
    n = len(people)
    best = None
    for perm in itertools.permutations(people):
        total = sum(pair_weight[(perm[i], perm[i + 1])] for i in range(n - 1))
        if best is None or total > best:
            best = total
    assert best is not None
    return best


EXAMPLE = """\
Alice would gain 54 happiness units by sitting next to Bob.
Alice would lose 79 happiness units by sitting next to Carol.
Alice would lose 2 happiness units by sitting next to David.
Bob would gain 83 happiness units by sitting next to Alice.
Bob would lose 7 happiness units by sitting next to Carol.
Bob would lose 63 happiness units by sitting next to David.
Carol would lose 62 happiness units by sitting next to Alice.
Carol would gain 60 happiness units by sitting next to Bob.
Carol would gain 55 happiness units by sitting next to David.
David would gain 46 happiness units by sitting next to Alice.
David would lose 7 happiness units by sitting next to Bob.
David would gain 41 happiness units by sitting next to Carol.
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 286, f"Expected 286, got {solve(EXAMPLE)}"
    data = get_data(day=13, year=2015)
    print(solve(data))
