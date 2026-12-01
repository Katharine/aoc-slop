import heapq
from aocd import get_data

EXAMPLE = """\
1163751742
1381373672
2136511328
3694931569
7463417111
1319128137
1359912421
3125421639
1293138521
2311944581
"""


def solve(data: str) -> int:
    base = [[int(ch) for ch in line] for line in data.strip().splitlines()]
    br, bc = len(base), len(base[0])
    rows, cols = br * 5, bc * 5

    grid = [
        (base[r % br][c % bc] - 1 + (r // br) + (c // bc)) % 9 + 1
        for r in range(rows)
        for c in range(cols)
    ]

    inf = 10**9
    dist = [inf] * (rows * cols)
    dist[0] = 0
    target = rows * cols - 1
    heap = [(0, 0)]

    while heap:
        d, idx = heapq.heappop(heap)
        if d > dist[idx]:
            continue
        if idx == target:
            return d
        r, c = divmod(idx, cols)
        if r > 0:
            nidx = idx - cols
            nd = d + grid[nidx]
            if nd < dist[nidx]:
                dist[nidx] = nd
                heapq.heappush(heap, (nd, nidx))
        if r + 1 < rows:
            nidx = idx + cols
            nd = d + grid[nidx]
            if nd < dist[nidx]:
                dist[nidx] = nd
                heapq.heappush(heap, (nd, nidx))
        if c > 0:
            nidx = idx - 1
            nd = d + grid[nidx]
            if nd < dist[nidx]:
                dist[nidx] = nd
                heapq.heappush(heap, (nd, nidx))
        if c + 1 < cols:
            nidx = idx + 1
            nd = d + grid[nidx]
            if nd < dist[nidx]:
                dist[nidx] = nd
                heapq.heappush(heap, (nd, nidx))

    raise RuntimeError("No path found")


if __name__ == "__main__":
    assert solve(EXAMPLE) == 315, f"Expected 315, got {solve(EXAMPLE)}"
    data = get_data(day=15, year=2021)
    print(solve(data))
