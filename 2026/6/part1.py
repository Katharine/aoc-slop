from collections import defaultdict
from pathlib import Path
from aocd import get_data


def parse_graph(text: str) -> dict[str, set[str]]:
    adj: dict[str, set[str]] = defaultdict(set)
    for line in text.strip().splitlines():
        u, rest = line.split("-")
        for v in rest.split(","):
            adj[u].add(v)
            adj[v].add(u)
    return adj


def unfold_grid(adj: dict[str, set[str]]) -> list[list[str]]:
    total = len(adj)
    n = round(total**0.5)
    assert n * n == total, f"Expected square grid, got {total} nodes"

    corners = [u for u, nbrs in adj.items() if len(nbrs) == 2]
    assert len(corners) == 4, f"Expected 4 corners, got {len(corners)}"

    start = corners[0]
    used = {start}
    row0 = [start]
    # Walk along one boundary edge from start to an adjacent corner
    curr = next(iter(adj[start]))
    while True:
        row0.append(curr)
        used.add(curr)
        if len(adj[curr]) == 2:
            break
        # Next boundary node along the edge has degree <= 3 and isn't used
        nxt_candidates = [v for v in adj[curr] if v not in used and len(adj[v]) <= 3]
        assert len(nxt_candidates) == 1, f"Ambiguous edge at {curr}: {nxt_candidates}"
        curr = nxt_candidates[0]

    assert len(row0) == n, f"Expected edge length {n}, got {len(row0)}"

    grid = [row0]
    for r in range(1, n):
        prev_row = grid[r - 1]
        c0_candidates = [v for v in adj[prev_row[0]] if v not in used]
        assert len(c0_candidates) == 1
        row = [c0_candidates[0]]
        used.add(c0_candidates[0])
        for c in range(1, n):
            common = (adj[prev_row[c]] & adj[row[c - 1]]) - used
            assert len(common) == 1, f"Expected unique cell at ({r}, {c}), got {common}"
            node = next(iter(common))
            row.append(node)
            used.add(node)
        grid.append(row)

    # Verify all edges match grid adjacency
    edge_count = sum(len(nbrs) for nbrs in adj.values()) // 2
    assert edge_count == 2 * n * (n - 1), f"Unexpected edge count {edge_count}"
    for r in range(n):
        for c in range(n):
            expected = set()
            if r > 0:
                expected.add(grid[r - 1][c])
            if r + 1 < n:
                expected.add(grid[r + 1][c])
            if c > 0:
                expected.add(grid[r][c - 1])
            if c + 1 < n:
                expected.add(grid[r][c + 1])
            assert adj[grid[r][c]] == expected
    return grid


def solve(text: str) -> str:
    adj = parse_graph(text)
    grid = unfold_grid(adj)
    n = len(grid)
    assert n % 2 == 1, f"Expected odd side length, got {n}"
    mid = n // 2
    return grid[mid][mid]


EXAMPLE = """\
7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == "6"
    data = get_data(day=6, year=2026)
    print(solve(data))
