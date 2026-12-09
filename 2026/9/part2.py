from aocd import get_data

DIRS = {"N": (-1, 0), "S": (1, 0), "W": (0, -1), "E": (0, 1)}
SHAPES = {
    "|": frozenset(["N", "S"]),
    "-": frozenset(["W", "E"]),
    "F": frozenset(["S", "E"]),
    "7": frozenset(["S", "W"]),
    "L": frozenset(["N", "E"]),
    "J": frozenset(["N", "W"]),
}
DIRS_TO_SHAPE = {v: k for k, v in SHAPES.items()}
COSTS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def solve(data: str) -> int:
    grid = data.splitlines()
    rows, cols = len(grid), len(grid[0])

    edges: dict[tuple[tuple[int, int], tuple[int, int]], bool | None] = {}
    cell_edges: dict[tuple[int, int], dict[str, tuple[tuple[int, int], tuple[int, int]]]] = {}
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "#":
                continue
            dmap = {}
            for d, (dr, dc) in DIRS.items():
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
                    e = ((r, c), (nr, nc)) if (r, c) < (nr, nc) else ((nr, nc), (r, c))
                    edges[e] = None
                    dmap[d] = e
            cell_edges[(r, c)] = dmap

    total_cells = len(cell_edges)

    def set_edge(e, val: bool) -> bool:
        if edges[e] is None:
            edges[e] = val
            return True
        assert edges[e] == val, f"Contradiction on edge {e}"
        return False

    for (r, c), dmap in cell_edges.items():
        ch = grid[r][c]
        if ch in SHAPES:
            for d, e in dmap.items():
                set_edge(e, d in SHAPES[ch])

    changed = True
    while changed:
        changed = False
        # 1. Degree-2 local propagation
        for dmap in cell_edges.values():
            trues = [e for e in dmap.values() if edges[e] is True]
            unk = [e for e in dmap.values() if edges[e] is None]
            if len(trues) == 2:
                for e in unk:
                    if set_edge(e, False):
                        changed = True
            elif len(trues) + len(unk) == 2:
                for e in unk:
                    if set_edge(e, True):
                        changed = True
        if changed:
            continue

        # 2. Prevent premature closed loops smaller than total_cells
        adj: dict[tuple[int, int], list[tuple[int, int]]] = {cell: [] for cell in cell_edges}
        for (u, v), val in edges.items():
            if val is True:
                adj[u].append(v)
                adj[v].append(u)
        visited = set()
        for cell in cell_edges:
            if cell in visited or len(adj[cell]) != 1:
                continue
            path = [cell]
            visited.add(cell)
            prev, cur = cell, adj[cell][0]
            while True:
                path.append(cur)
                visited.add(cur)
                nxts = [x for x in adj[cur] if x != prev]
                if not nxts:
                    break
                prev, cur = cur, nxts[0]
            if len(path) < total_cells:
                u, v = path[0], path[-1]
                e = (u, v) if u < v else (v, u)
                if e in edges and edges[e] is None:
                    set_edge(e, False)
                    changed = True

    assert all(v is not None for v in edges.values()), "Unresolved edges remain"

    # Verify single connected loop and consistency with input clues
    adj = {cell: [] for cell in cell_edges}
    for (u, v), val in edges.items():
        if val:
            adj[u].append(v)
            adj[v].append(u)
    assert all(len(nbrs) == 2 for nbrs in adj.values())
    start = next(iter(cell_edges))
    seen = {start}
    stack = [start]
    while stack:
        cur = stack.pop()
        for nxt in adj[cur]:
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    assert len(seen) == total_cells, f"Expected 1 component of size {total_cells}, got {len(seen)}"

    total = 0
    for (r, c), dmap in cell_edges.items():
        dirs = frozenset(d for d, e in dmap.items() if edges[e])
        sh = DIRS_TO_SHAPE[dirs]
        if grid[r][c] in SHAPES:
            assert sh == grid[r][c]
        total += COSTS[sh] * (1 + r + 1000 * c)
    return total


if __name__ == "__main__":
    print(solve(get_data(day=9, year=2026)))
