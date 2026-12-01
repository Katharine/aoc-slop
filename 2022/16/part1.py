from collections import deque
import re
from aocd import get_data

EXAMPLE = """Valve AA has flow rate=0; tunnels lead to valves DD, II, BB
Valve BB has flow rate=13; tunnels lead to valves CC, AA
Valve CC has flow rate=2; tunnels lead to valves DD, BB
Valve DD has flow rate=20; tunnels lead to valves CC, AA, EE
Valve EE has flow rate=3; tunnels lead to valves FF, DD
Valve FF has flow rate=0; tunnels lead to valves EE, GG
Valve GG has flow rate=0; tunnels lead to valves FF, HH
Valve HH has flow rate=22; tunnel leads to valve GG
Valve II has flow rate=0; tunnels lead to valves AA, JJ
Valve JJ has flow rate=21; tunnel leads to valve II"""


def parse(data: str):
    flow = {}
    adj = {}
    pattern = re.compile(r"Valve (\w+) has flow rate=(\d+); tunnels? leads? to valves? (.+)")
    for line in data.strip().splitlines():
        m = pattern.match(line.strip())
        assert m, f"Failed to parse: {line}"
        name, rate, neighbors = m.group(1), int(m.group(2)), m.group(3).split(", ")
        flow[name] = rate
        adj[name] = neighbors
    return flow, adj


def compute_distances(adj: dict[str, list[str]], nodes: list[str]) -> dict[str, dict[str, int]]:
    dists = {}
    for start in nodes:
        d = {start: 0}
        q = deque([start])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in d:
                    d[v] = d[u] + 1
                    q.append(v)
        dists[start] = d
    return dists


def solve(data: str, total_time: int = 30) -> int:
    flow, adj = parse(data)
    useful = [v for v, r in flow.items() if r > 0]
    key_nodes = list(set(useful + ["AA"]))
    dists = compute_distances(adj, key_nodes)

    n = len(useful)
    rates = [flow[v] for v in useful]
    # dist_mat[i][j] = distance from useful[i] to useful[j], index n is "AA"
    dist_mat = [[dists[useful[i]][useful[j]] for j in range(n)] for i in range(n)]
    start_dists = [dists["AA"][useful[j]] for j in range(n)]

    best = 0

    def dfs(u_idx: int, time_left: int, mask: int, pressure: int):
        nonlocal best
        if pressure > best:
            best = pressure
        d_row = start_dists if u_idx == n else dist_mat[u_idx]
        for nxt in range(n):
            bit = 1 << nxt
            if mask & bit:
                continue
            rem = time_left - d_row[nxt] - 1
            if rem > 0:
                dfs(nxt, rem, mask | bit, pressure + rates[nxt] * rem)

    dfs(n, total_time, 0, 0)
    return best


if __name__ == "__main__":
    ex_ans = solve(EXAMPLE, 30)
    assert ex_ans == 1651, f"Expected 1651, got {ex_ans}"
    data = get_data(day=16, year=2022)
    print(solve(data, 30))
