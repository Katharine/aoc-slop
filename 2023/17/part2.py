import heapq
from aocd import get_data

EXAMPLE1 = """\
2413432311323
3215453535623
3255245654254
3446585845452
4546657867536
1438598798454
4457876987766
3637877979653
4654967986887
4564679986453
1224686865563
2546548887735
4322674655533
"""

EXAMPLE2 = """\
111111111111
999999999991
999999999991
999999999991
999999999991
"""


def solve(data: str, min_steps: int = 4, max_steps: int = 10) -> int:
    grid = [[int(ch) for ch in line] for line in data.strip().splitlines()]
    rows = len(grid)
    cols = len(grid[0])
    target = (rows - 1, cols - 1)

    INF = 10**18
    dist = [[[INF, INF] for _ in range(cols)] for _ in range(rows)]
    dist[0][0][0] = 0
    dist[0][0][1] = 0

    pq: list[tuple[int, int, int, int]] = [(0, 0, 0, 0), (0, 0, 0, 1)]
    dirs = (((0, 1), (0, -1)), ((1, 0), (-1, 0)))

    while pq:
        cost, r, c, axis = heapq.heappop(pq)
        if cost > dist[r][c][axis]:
            continue
        if (r, c) == target:
            return cost

        next_axis = 1 - axis
        for dr, dc in dirs[axis]:
            nc = cost
            nr, nc_col = r, c
            for step in range(1, max_steps + 1):
                nr += dr
                nc_col += dc
                if 0 <= nr < rows and 0 <= nc_col < cols:
                    nc += grid[nr][nc_col]
                    if step >= min_steps and nc < dist[nr][nc_col][next_axis]:
                        dist[nr][nc_col][next_axis] = nc
                        heapq.heappush(pq, (nc, nr, nc_col, next_axis))
                else:
                    break

    raise RuntimeError("No path found")


if __name__ == "__main__":
    assert solve(EXAMPLE1) == 94, f"Example 1 failed: {solve(EXAMPLE1)}"
    assert solve(EXAMPLE2) == 71, f"Example 2 failed: {solve(EXAMPLE2)}"
    data = get_data(day=17, year=2023)
    print(solve(data))
