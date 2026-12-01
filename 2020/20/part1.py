import math
from collections import defaultdict
from aocd import get_data

EXAMPLE = """Tile 2311:
..##.#..#.
##..#.....
#...##..#.
####.#...#
##.##.###.
##...#.###
.#.#.#..##
..#....#..
###...#.#.
..###..###

Tile 1951:
#.##...##.
#.####...#
.....#..##
#...######
.##.#....#
.###.#####
###.##.##.
.###....#.
..#.#..#.#
#...##.#..

Tile 1171:
####...##.
#..##.#..#
##.#..#.#.
.###.####.
..###.####
.##....##.
.#...####.
#.##.####.
####..#...
.....##...

Tile 1427:
###.##.#..
.#..#.##..
.#.##.#..#
#.#.#.##.#
....#...##
...##..##.
...#.#####
.#.####.#.
..#..###.#
..##.#..#.

Tile 1489:
##.#.#....
..##...#..
.##..##...
..#...#...
#####...#.
#..#.#.#.#
...#.#.#..
##.#...##.
..##.##.##
###.##.#..

Tile 2473:
#....####.
#..#.##...
#.##..#...
######.#.#
.#...#.#.#
.#########
.###.#..#.
########.#
##...##.#.
..###.#.#.

Tile 2971:
..#.#....#
#...###...
#.#.###...
##.##..#..
.#####..##
.#..####.#
#..#.#..#.
..####.###
..#.#.###.
...#.#.#.#

Tile 2729:
...#.#.#.#
####.#....
..#.#.....
....#..#.#
.##..##.#.
.#.####...
####.#.#..
##.####...
##..#.##..
#.##...##.

Tile 3079:
#.#.#####.
.#..######
..#.......
######....
####.#..#.
.#...#.##.
#.#####.##
..#.###...
..#.......
..#.###..."""


def parse_tiles(raw: str) -> dict[int, list[str]]:
    tiles = {}
    for block in raw.strip().split("\n\n"):
        lines = block.splitlines()
        tile_id = int(lines[0].split()[1].rstrip(":"))
        tiles[tile_id] = lines[1:]
    return tiles


def canonical(edge: str) -> str:
    return min(edge, edge[::-1])


def get_edges(grid: list[str]) -> tuple[str, str, str, str]:
    top = grid[0]
    bottom = grid[-1]
    left = "".join(row[0] for row in grid)
    right = "".join(row[-1] for row in grid)
    return top, right, bottom, left


def orientations(grid: list[str]):
    g = grid
    for _ in range(2):
        for _ in range(4):
            yield g
            # rotate 90 degrees clockwise
            g = ["".join(row[c] for row in reversed(g)) for c in range(len(g[0]))]
        # flip horizontally
        g = [row[::-1] for row in g]


def assemble(tiles: dict[int, list[str]]):
    n = math.isqrt(len(tiles))
    assert n * n == len(tiles)

    edge_map = defaultdict(list)
    for tid, grid in tiles.items():
        for e in get_edges(grid):
            edge_map[canonical(e)].append(tid)

    # Find corners: tiles with exactly 2 unique (unmatched) edges
    corners = []
    for tid, grid in tiles.items():
        shared = sum(1 for e in get_edges(grid) if len(edge_map[canonical(e)]) > 1)
        if shared == 2:
            corners.append(tid)

    # Assemble full grid to verify validity
    board = [[None] * n for _ in range(n)]
    used = set()

    # Pick first corner and orient it so top and left are unmatched
    start_tid = corners[0]
    for g in orientations(tiles[start_tid]):
        top, right, bottom, left = get_edges(g)
        if len(edge_map[canonical(top)]) == 1 and len(edge_map[canonical(left)]) == 1:
            board[0][0] = (start_tid, g)
            used.add(start_tid)
            break

    assert board[0][0] is not None

    for r in range(n):
        for c in range(n):
            if r == 0 and c == 0:
                continue
            need_top = get_edges(board[r - 1][c][1])[2] if r > 0 else None
            need_left = get_edges(board[r][c - 1][1])[1] if c > 0 else None

            candidates = None
            if need_top is not None:
                cands = set(edge_map[canonical(need_top)]) - used
                candidates = cands if candidates is None else candidates & cands
            if need_left is not None:
                cands = set(edge_map[canonical(need_left)]) - used
                candidates = cands if candidates is None else candidates & cands

            found = None
            for tid in candidates:
                for g in orientations(tiles[tid]):
                    top, right, bottom, left = get_edges(g)
                    if need_top is not None and top != need_top:
                        continue
                    if need_left is not None and left != need_left:
                        continue
                    if r == 0 and len(edge_map[canonical(top)]) != 1:
                        continue
                    if c == 0 and len(edge_map[canonical(left)]) != 1:
                        continue
                    found = (tid, g)
                    break
                if found:
                    break
            assert found is not None, f"Failed at ({r}, {c})"
            board[r][c] = found
            used.add(found[0])

    return board, corners


def solve(raw: str) -> int:
    tiles = parse_tiles(raw)
    board, corners = assemble(tiles)
    n = len(board)
    board_corners = [
        board[0][0][0],
        board[0][n - 1][0],
        board[n - 1][0][0],
        board[n - 1][n - 1][0],
    ]
    assert set(board_corners) == set(corners)
    return math.prod(board_corners)


if __name__ == "__main__":
    ex_ans = solve(EXAMPLE)
    assert ex_ans == 20899048083289, f"Expected 20899048083289, got {ex_ans}"
    data = get_data(day=20, year=2020)
    print(solve(data))
