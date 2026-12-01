from collections import defaultdict, deque
import heapq
from aocd import get_data


def parse_maze(raw: str):
    lines = raw.splitlines()
    height = len(lines)
    width = max(len(line) for line in lines)
    grid = [line.ljust(width) for line in lines]

    maze_rows = [r for r in range(height) for c in range(width) if grid[r][c] in "#."]
    maze_cols = [c for r in range(height) for c in range(width) if grid[r][c] in "#."]
    min_r, max_r = min(maze_rows), max(maze_rows)
    min_c, max_c = min(maze_cols), max(maze_cols)

    portals_by_name: dict[str, list[tuple[int, int]]] = defaultdict(list)

    for r in range(height):
        for c in range(width):
            ch = grid[r][c]
            if not ch.isupper():
                continue
            if c + 1 < width and grid[r][c + 1].isupper():
                label = ch + grid[r][c + 1]
                if c - 1 >= 0 and grid[r][c - 1] == ".":
                    portals_by_name[label].append((r, c - 1))
                elif c + 2 < width and grid[r][c + 2] == ".":
                    portals_by_name[label].append((r, c + 2))
            if r + 1 < height and grid[r + 1][c].isupper():
                label = ch + grid[r + 1][c]
                if r - 1 >= 0 and grid[r - 1][c] == ".":
                    portals_by_name[label].append((r - 1, c))
                elif r + 2 < height and grid[r + 2][c] == ".":
                    portals_by_name[label].append((r + 2, c))

    start = portals_by_name["AA"][0]
    end = portals_by_name["ZZ"][0]

    # Map each portal tile to (partner_tile, delta_level)
    # Inner portal -> +1 (deeper), Outer portal -> -1 (outward)
    warp: dict[tuple[int, int], tuple[tuple[int, int], int]] = {}
    for label, positions in portals_by_name.items():
        if label in ("AA", "ZZ"):
            assert len(positions) == 1, f"Expected 1 {label}, got {positions}"
            continue
        assert len(positions) == 2, f"Expected 2 {label}, got {positions}"
        a, b = positions
        a_outer = a[0] in (min_r, max_r) or a[1] in (min_c, max_c)
        b_outer = b[0] in (min_r, max_r) or b[1] in (min_c, max_c)
        assert a_outer != b_outer, f"Portal {label} outer check failed: {a} ({a_outer}), {b} ({b_outer})"
        warp[a] = (b, -1 if a_outer else 1)
        warp[b] = (a, -1 if b_outer else 1)

    return grid, start, end, warp


def build_portal_graph(grid, start, end, warp):
    height = len(grid)
    width = len(grid[0])
    nodes = set(warp.keys()) | {start, end}
    adj: dict[tuple[int, int], list[tuple[tuple[int, int], int]]] = defaultdict(list)

    for src in nodes:
        q = deque([(src[0], src[1], 0)])
        visited = {src}
        while q:
            r, c, dist = q.popleft()
            if dist > 0 and (r, c) in nodes:
                adj[src].append(((r, c), dist))
                continue
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < height and 0 <= nc < width and grid[nr][nc] == ".":
                    if (nr, nc) not in visited:
                        visited.add((nr, nc))
                        q.append((nr, nc, dist + 1))

    return adj


def solve(raw: str) -> int:
    grid, start, end, warp = parse_maze(raw)
    adj = build_portal_graph(grid, start, end, warp)

    # State: (pos, level), where pos is start or a tile just arrived at via warp
    # Goal is reaching (end, 0)
    pq: list[tuple[int, tuple[int, int], int]] = [(0, start, 0)]
    best: dict[tuple[tuple[int, int], int], int] = {(start, 0): 0}

    while pq:
        dist, pos, level = heapq.heappop(pq)
        if dist > best[(pos, level)]:
            continue
        if pos == end and level == 0:
            return dist

        for nxt, step_dist in adj[pos]:
            if nxt == end:
                if level == 0:
                    nd = dist + step_dist
                    state = (end, 0)
                    if nd < best.get(state, float("inf")):
                        best[state] = nd
                        heapq.heappush(pq, (nd, end, 0))
            elif nxt == start:
                continue
            else:
                partner, dlevel = warp[nxt]
                nlevel = level + dlevel
                if nlevel < 0:
                    continue
                nd = dist + step_dist + 1
                state = (partner, nlevel)
                if nd < best.get(state, float("inf")):
                    best[state] = nd
                    heapq.heappush(pq, (nd, partner, nlevel))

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

EXAMPLE_3 = """\
             Z L X W       C                 
             Z P Q B       K                 
  ###########.#.#.#.#######.###############  
  #...#.......#.#.......#.#.......#.#.#...#  
  ###.#.#.#.#.#.#.#.###.#.#.#######.#.#.###  
  #.#...#.#.#...#.#.#...#...#...#.#.......#  
  #.###.#######.###.###.#.###.###.#.#######  
  #...#.......#.#...#...#.............#...#  
  #.#########.#######.#.#######.#######.###  
  #...#.#    F       R I       Z    #.#.#.#  
  #.###.#    D       E C       H    #.#.#.#  
  #.#...#                           #...#.#  
  #.###.#                           #.###.#  
  #.#....OA                       WB..#.#..ZH
  #.###.#                           #.#.#.#  
CJ......#                           #.....#  
  #######                           #######  
  #.#....CK                         #......IC
  #.###.#                           #.###.#  
  #.....#                           #...#.#  
  ###.###                           #.#.#.#  
XF....#.#                         RF..#.#.#  
  #####.#                           #######  
  #......CJ                       NM..#...#  
  ###.#.#                           #.###.#  
RE....#.#                           #......RF
  ###.###        X   X       L      #.#.#.#  
  #.....#        F   Q       P      #.#.#.#  
  ###.###########.###.#######.#########.###  
  #.....#...#.....#.......#...#.....#.#...#  
  #####.#.###.#######.#######.###.###.#.#.#  
  #.......#.......#.#.#.#.#...#...#...#.#.#  
  #####.###.#####.#.#.#.#.###.###.#.###.###  
  #.......#.....#.#...#...............#...#  
  #############.#.#.###.###################  
               A O F   N                     
               A A D   M                     """


if __name__ == "__main__":
    assert solve(EXAMPLE_1) == 26, f"Example 1 failed: {solve(EXAMPLE_1)}"
    assert solve(EXAMPLE_3) == 396, f"Example 3 failed: {solve(EXAMPLE_3)}"
    data = get_data(day=20, year=2019)
    print(solve(data))
