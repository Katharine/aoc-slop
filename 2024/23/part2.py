from collections import defaultdict
from aocd import get_data


def solve(data: str) -> str:
    adj: dict[str, set[str]] = defaultdict(set)
    for line in data.strip().splitlines():
        a, b = line.split("-")
        adj[a].add(b)
        adj[b].add(a)

    best: set[str] = set()

    def bron_kerbosch(r: set[str], p: set[str], x: set[str]) -> None:
        nonlocal best
        if not p and not x:
            if len(r) > len(best):
                best = set(r)
            return
        if len(r) + len(p) <= len(best):
            return
        pivot = max(p | x, key=lambda u: len(adj[u] & p))
        for v in list(p - adj[pivot]):
            bron_kerbosch(r | {v}, p & adj[v], x & adj[v])
            p.remove(v)
            x.add(v)

    bron_kerbosch(set(), set(adj.keys()), set())
    return ",".join(sorted(best))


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
    assert solve(EXAMPLE) == "co,de,ka,ta"
    data = get_data(day=23, year=2024)
    print(solve(data))
