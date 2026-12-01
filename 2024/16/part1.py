import heapq
from aocd import get_data

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # E, S, W, N


def solve(data: str) -> int:
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0])
    start = end = None
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "S":
                start = (r, c)
            elif grid[r][c] == "E":
                end = (r, c)

    assert start is not None and end is not None
    pq = [(0, start[0], start[1], 0)]
    dist = {(start[0], start[1], 0): 0}

    while pq:
        cost, r, c, d = heapq.heappop(pq)
        if cost > dist.get((r, c, d), float("inf")):
            continue
        if (r, c) == end:
            return cost

        # Move forward
        dr, dc = DIRS[d]
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != "#":
            ncost = cost + 1
            if ncost < dist.get((nr, nc, d), float("inf")):
                dist[(nr, nc, d)] = ncost
                heapq.heappush(pq, (ncost, nr, nc, d))

        # Turn left or right
        for nd in ((d + 1) % 4, (d - 1) % 4):
            ncost = cost + 1000
            if ncost < dist.get((r, c, nd), float("inf")):
                dist[(r, c, nd)] = ncost
                heapq.heappush(pq, (ncost, r, c, nd))

    raise ValueError("No path found")


EXAMPLE_1 = """###############
#.......#....E#
#.#.###.#.###.#
#.....#.#...#.#
#.###.#####.#.#
#.#.#.......#.#
#.#.#####.###.#
#...........#.#
###.#.#####.#.#
#...#.....#.#.#
#.#.#.###.#.#.#
#.....#...#.#.#
#.###.#.#.#.#.#
#S..#.....#...#
###############"""

EXAMPLE_2 = """#################
#...#...#...#..E#
#.#.#.#.#.#.#.#.#
#.#.#.#...#...#.#
#.#.#.#.###.#.#.#
#...#.#.#.....#.#
#.#.#.#.#.#####.#
#.#...#.#.#.....#
#.#.#####.#.###.#
#.#.#.......#...#
#.#.###.#####.###
#.#.#...#.....#.#
#.#.#.#####.###.#
#.#.#.........#.#
#.#.#.#########.#
#S#.............#
#################"""


if __name__ == "__main__":
    assert solve(EXAMPLE_1) == 7036, solve(EXAMPLE_1)
    assert solve(EXAMPLE_2) == 11048, solve(EXAMPLE_2)
    data = get_data(day=16, year=2024)
    print(solve(data))
