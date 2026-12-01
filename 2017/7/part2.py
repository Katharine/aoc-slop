from collections import Counter
import re
from aocd import get_data

EXAMPLE = """pbga (66)
xhth (57)
ebii (61)
havc (66)
ktlj (57)
fwft (72) -> ktlj, cntj, xhth
qoyq (66)
padx (45) -> pbga, havc, qoyq
tknk (41) -> ugml, padx, fwft
jptl (61)
ugml (68) -> gyxo, ebii, jptl
gyxo (61)
cntj (57)
"""


def parse(text: str) -> tuple[dict[str, int], dict[str, list[str]]]:
    weights: dict[str, int] = {}
    children: dict[str, list[str]] = {}
    for line in text.strip().splitlines():
        m = re.match(r"^(\w+)\s+\((\d+)\)(?:\s+->\s+(.+))?$", line.strip())
        if not m:
            raise ValueError(f"Cannot parse line: {line!r}")
        name, weight, rest = m.group(1), int(m.group(2)), m.group(3)
        weights[name] = weight
        children[name] = [c.strip() for c in rest.split(",")] if rest else []
    return weights, children


def solve(text: str) -> int:
    weights, children = parse(text)
    all_children = {c for kids in children.values() for c in kids}
    roots = set(weights.keys()) - all_children
    assert len(roots) == 1
    root = next(iter(roots))

    totals: dict[str, int] = {}

    def calc_total(node: str) -> int:
        t = weights[node] + sum(calc_total(c) for c in children[node])
        totals[node] = t
        return t

    calc_total(root)

    def is_balanced(node: str) -> bool:
        kids = children[node]
        if not kids:
            return True
        return len({totals[c] for c in kids}) == 1 and all(is_balanced(c) for c in kids)

    curr = root
    target_total: int | None = None
    while True:
        kids = children[curr]
        counts = Counter(totals[c] for c in kids)
        if len(counts) <= 1:
            assert target_total is not None
            new_weight = weights[curr] + (target_total - totals[curr])
            # Verify changing curr's weight balances the entire tree
            test_weights = dict(weights)
            test_weights[curr] = new_weight

            def verify(node: str) -> int:
                sub = [verify(c) for c in children[node]]
                assert len(set(sub)) <= 1, f"Still unbalanced at {node}: {sub}"
                return test_weights[node] + sum(sub)

            verify(root)
            return new_weight

        assert len(counts) == 2, f"Unexpected weight distribution at {curr}: {counts}"
        if len(kids) >= 3:
            good_w = max(counts, key=lambda w: counts[w])
            bad_w = min(counts, key=lambda w: counts[w])
            assert counts[bad_w] == 1
            bad_child = next(c for c in kids if totals[c] == bad_w)
            curr = bad_child
            target_total = good_w
        else:
            # Exactly 2 children with different totals
            c0, c1 = kids
            b0, b1 = is_balanced(c0), is_balanced(c1)
            if not b0 and b1:
                curr, target_total = c0, totals[c1]
            elif b0 and not b1:
                curr, target_total = c1, totals[c0]
            else:
                assert target_total is not None
                rem = target_total - weights[curr]
                assert rem % 2 == 0
                good_w = rem // 2
                bad_child = c0 if totals[c0] != good_w else c1
                curr, target_total = bad_child, good_w


if __name__ == "__main__":
    assert solve(EXAMPLE) == 60
    data = get_data(day=7, year=2017)
    print(solve(data))
