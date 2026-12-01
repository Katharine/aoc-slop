from collections import defaultdict, deque
from aocd import get_data


def parse_maze(raw: str):
    lines = raw.splitlines()
    height = len(lines)
    width = max(len(line) for line in lines)
    grid = [line.ljust(width) for line in lines]

    portals_by_name: dict[str, list[tuple[int, int]]] = defaultdict(list)

    for r in range(height):
        for c in range(width):
            ch = grid[r][c]
            if not ch.isupper():
                continue
            # Horizontal label
            if c + 1 < width and grid[r][c + 1].isupper():
                label = ch + grid[r][c + 1]
                if c - 1 >= 0 and grid[r][c - 1] == ".":
                    portals_by_name[label].append((r, c - 1))
                elif c + 2 < width and grid[r][c + 2] == ".":
                    portals_by_name[label].append((r, c + 2))
            # Vertical label
            if r + 1 < height and grid[r + 1][c].isupper():
                label = ch + grid[r + 1][c]
                if r - 1 >= 0 and grid[r - 1][c] == ".":
                    portals_by_name[label].append((r - 1, c))
                elif r + 2 < height and grid[r + 2][c] == ".":
                    portals_by_name[label].append((r + 2, c))

    start = portals_by_name["AA"][0]
    end = portals_by_name["ZZ"][0]
    warp: dict[tuple[int, int], tuple[int, int]] = {}
    for label, positions in portals_by_name.items():
        if label in ("AA", "ZZ"):
            assert len(positions) == 1, f"Expected 1 {label}, got {positions}"
            continue
        assert len(positions) == 2, f"Expected 2 {label}, got {positions}"
        a, b = positions
        warp[a] = b
        warp[b] = a

    return grid, start, end, warp


def solve(raw: str) -> int:
    grid, start, end, warp = parse_maze(raw)
    height = len(grid)
    width = len(grid[0])

    q = deque([(start[0], start[1], 0)])
    visited = {start}

    while q:
        r, c, dist = q.popleft()
        if (r, c) == end:
            return dist

        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < height and 0 <= nc < width and grid[nr][nc] == ".":
                if (nr, nc) not in visited:
                    visited.add((nr, nc))
                    q.append((nr, nc, dist + 1))

        if (r, c) in warp:
            wr, wc = warp[(r, c)]
            if (wr, wc) not in visited:
                visited.add((wr, wc))
                q.append((wr, wc, dist + 1))

    raise ValueError("No path found")


EXAMPLE_1 = """\
         A           
         A           
  #######.#########  
  #######.........#  
  #######.#######.#  
  #######.#######.#  
  #######.#######.#  
  #####  B    ###.#  
BC...##  C    ###.#  
  ##.##       ###.#  
  ##...DE  F  ###.#  
  #####    G  ###.#  
  #########.#####.#  
DE..#######...###.#  
  #.#########.###.#  
FG..#########.....#  
  ###########.#####  
             Z       
             Z       """

EXAMPLE_2 = """\
                   A               
                   A               
  #################.#############  
  #.#...#...................#.#.#  
  #.#.#.###.###.###.#########.#.#  
  #.#.#.......#...#.....#.#.#...#  
  #.#########.###.#####.#.#.###.#  
  #.............#.#.....#.......#  
  ###.###########.###.#####.#.#.#  
  #.....#        A   C    #.#.#.#  
  #######        S   P    #####.#  
  #.#...#                 #......VT
  #.#.#.#                 #.#####  
  #...#.#               YN....#.#  
  #.###.#                 #####.#  
DI....#.#                 #.....#  
  #####.#                 #.###.#  
ZZ......#               QG....#..AS
  ###.###                 #######  
JO..#.#.#                 #.....#  
  #.#.#.#                 ###.#.#  
  #...#..DI             BU....#..LF
  #####.#                 #.#####  
YN......#               VT..#....QG
  #.###.#                 #.###.#  
  #.#...#                 #.....#  
  ###.###    J L     J    #.#.###  
  #.....#    O F     P    #.#...#  
  #.###.#####.#.#####.#####.###.#  
  #...#.#.#...#.....#.....#.#...#  
  #.#####.###.###.#.#.#########.#  
  #...#.#.....#...#.#.#.#.....#.#  
  #.###.#####.###.###.#.#.#######  
  #.#.........#...#.............#  
  #########.###.###.#############  
           B   J   C               
           U   P   P               """


if __name__ == "__main__":
    assert solve(EXAMPLE_1) == 23, f"Example 1 failed: {solve(EXAMPLE_1)}"
    assert solve(EXAMPLE_2) == 58, f"Example 2 failed: {solve(EXAMPLE_2)}"
    data = get_data(day=20, year=2019)
    print(solve(data))
