from collections import defaultdict
from aocd import get_data


def parse(data: str) -> list[tuple[int, int]]:
    components = []
    for line in data.strip().splitlines():
        a, b = line.split("/")
        components.append((int(a), int(b)))
    return components


def solve(data: str) -> int:
    components = parse(data)
    adj: dict[int, list[tuple[int, int]]] = defaultdict(list)
    loops: dict[int, int] = defaultdict(int)

    for idx, (a, b) in enumerate(components):
        if a == b:
            loops[a] += a + b
        else:
            adj[a].append((b, idx))
            adj[b].append((a, idx))

    used = [False] * len(components)
    used_loop: set[int] = set()
    best = 0

    def dfs(port: int, strength: int) -> None:
        nonlocal best
        added_loop = False
        if port in loops and port not in used_loop:
            used_loop.add(port)
            strength += loops[port]
            added_loop = True

        if strength > best:
            best = strength

        for nxt, idx in adj[port]:
            if not used[idx]:
                used[idx] = True
                dfs(nxt, strength + port + nxt)
                used[idx] = False

        if added_loop:
            used_loop.remove(port)

    dfs(0, 0)
    return best


EXAMPLE = """\
0/2
2/2
2/3
3/4
3/5
0/1
10/1
9/10
"""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 31, f"Expected 31, got {solve(EXAMPLE)}"
    data = get_data(day=24, year=2017)
    print(solve(data))
