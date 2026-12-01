from collections import defaultdict
from functools import cache
from aocd import get_data


def solve(data: str) -> int:
    adj: dict[str, list[str]] = defaultdict(list)
    for line in data.strip().splitlines():
        a, b = line.strip().split("-")
        adj[a].append(b)
        adj[b].append(a)

    small_caves = {c: i for i, c in enumerate(adj) if c.islower()}

    @cache
    def count_paths(node: str, visited: int, used_twice: bool) -> int:
        if node == "end":
            return 1
        total = 0
        for nxt in adj[node]:
            if nxt == "start":
                continue
            if nxt in small_caves:
                bit = 1 << small_caves[nxt]
                if visited & bit:
                    if not used_twice:
                        total += count_paths(nxt, visited, True)
                else:
                    total += count_paths(nxt, visited | bit, used_twice)
            else:
                total += count_paths(nxt, visited, used_twice)
        return total

    return count_paths("start", 1 << small_caves["start"], False)


if __name__ == "__main__":
    ex1 = """start-A
start-b
A-c
A-b
b-d
A-end
b-end"""
    assert solve(ex1) == 36, solve(ex1)

    ex2 = """dc-end
HN-start
start-kj
dc-start
dc-HN
LN-dc
HN-end
kj-sa
kj-HN
kj-dc"""
    assert solve(ex2) == 103, solve(ex2)

    ex3 = """fs-end
he-DX
fs-he
start-DX
pj-DX
end-zg
zg-sl
zg-pj
pj-he
RW-he
fs-DX
pj-RW
zg-RW
start-pj
he-WI
zg-he
pj-fs
start-RW"""
    assert solve(ex3) == 3509, solve(ex3)

    data = get_data(day=12, year=2021)
    print(solve(data))
