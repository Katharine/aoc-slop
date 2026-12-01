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
    loop_strength: dict[int, int] = defaultdict(int)
    loop_count: dict[int, int] = defaultdict(int)

    for idx, (a, b) in enumerate(components):
        if a == b:
            loop_strength[a] += a + b
            loop_count[a] += 1
        else:
            adj[a].append((b, idx))
            adj[b].append((a, idx))

    used = [False] * len(components)
    used_loop: set[int] = set()
    best_len = 0
    best_strength = 0

    def dfs(port: int, length: int, strength: int) -> None:
        nonlocal best_len, best_strength
        added_loop = False
        if port in loop_count and port not in used_loop:
            used_loop.add(port)
            length += loop_count[port]
            strength += loop_strength[port]
            added_loop = True

        if length > best_len or (length == best_len and strength > best_strength):
            best_len = length
            best_strength = strength

        for nxt, idx in adj[port]:
            if not used[idx]:
                used[idx] = True
                dfs(nxt, length + 1, strength + port + nxt)
                used[idx] = False

        if added_loop:
            used_loop.remove(port)

    dfs(0, 0, 0)
    return best_strength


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
    assert solve(EXAMPLE) == 19, f"Expected 19, got {solve(EXAMPLE)}"
    data = get_data(day=24, year=2017)
    print(solve(data))
