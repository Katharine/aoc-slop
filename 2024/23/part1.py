from collections import defaultdict
from aocd import get_data


def solve(data: str) -> int:
    adj: dict[str, set[str]] = defaultdict(set)
    for line in data.strip().splitlines():
        a, b = line.split("-")
        adj[a].add(b)
        adj[b].add(a)

    triangles: set[tuple[str, str, str]] = set()
    for a, neighbors in adj.items():
        if not a.startswith("t"):
            continue
        for b in neighbors:
            for c in neighbors & adj[b]:
                triangles.add(tuple(sorted((a, b, c))))

    return len(triangles)


EXAMPLE = """\
kh-tc
qp-kh
de-cg
ka-co
yn-aq
qp-ub
cg-tb
vc-aq
tb-ka
wh-tc
yn-cg
kh-ub
ta-co
de-co
tc-td
tb-wq
wh-td
ta-ka
td-qp
aq-cg
wq-ub
ub-vc
de-ta
wq-aq
wq-vc
wh-yn
ka-de
kh-ta
co-tc
wh-qp
tb-vc
td-yn
"""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 7
    data = get_data(day=23, year=2024)
    print(solve(data))
