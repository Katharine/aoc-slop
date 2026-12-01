from aocd import get_data

DIRS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def build_visible_graph(grid: list[str]) -> tuple[list[tuple[int, int]], list[int], list[list[int]]]:
    rows, cols = len(grid), len(grid[0])

    seat_idx: dict[tuple[int, int], int] = {}
    seats: list[tuple[int, int]] = []
    state: list[int] = []
    for r in range(rows):
        for c in range(cols):
            ch = grid[r][c]
            if ch in ("L", "#"):
                seat_idx[(r, c)] = len(seats)
                seats.append((r, c))
                state.append(1 if ch == "#" else 0)

    neighbors: list[list[int]] = []
    for r, c in seats:
        nbrs = []
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            while 0 <= nr < rows and 0 <= nc < cols:
                idx = seat_idx.get((nr, nc))
                if idx is not None:
                    nbrs.append(idx)
                    break
                nr += dr
                nc += dc
        neighbors.append(nbrs)

    return seats, state, neighbors


def solve(data: str) -> int:
    grid = [line.strip() for line in data.strip().splitlines()]
    seats, state, neighbors = build_visible_graph(grid)

    n = len(seats)
    while True:
        changed = False
        new_state = state[:]
        for i in range(n):
            occ = 0
            for j in neighbors[i]:
                occ += state[j]
            if state[i] == 0:
                if occ == 0:
                    new_state[i] = 1
                    changed = True
            else:
                if occ >= 5:
                    new_state[i] = 0
                    changed = True
        if not changed:
            break
        state = new_state

    return sum(state)


if __name__ == "__main__":
    # Verify visibility examples from puzzle description
    vis1 = """.......#.
...#.....
.#.......
.........
..#L....#
....#....
.........
#........
...#.....""".splitlines()
    seats1, state1, nbrs1 = build_visible_graph(vis1)
    idx1 = seats1.index((4, 3))
    assert sum(state1[j] for j in nbrs1[idx1]) == 8

    vis2 = """.............
.L.L.#.#.#.#.
.............""".splitlines()
    seats2, state2, nbrs2 = build_visible_graph(vis2)
    idx2 = seats2.index((1, 1))
    assert sum(state2[j] for j in nbrs2[idx2]) == 0
    assert len(nbrs2[idx2]) == 1

    vis3 = """.##.##.
#.#.#.#
##...##
...L...
##...##
#.#.#.#
.##.##.""".splitlines()
    seats3, state3, nbrs3 = build_visible_graph(vis3)
    idx3 = seats3.index((3, 3))
    assert sum(state3[j] for j in nbrs3[idx3]) == 0

    example = """L.LL.LL.LL
LLLLLLL.LL
L.L.L..L..
LLLL.LL.LL
L.LL.LL.LL
L.LLLLL.LL
..L.L.....
LLLLLLLLLL
L.LLLLLL.L
L.LLLLL.LL"""
    assert solve(example) == 26, f"Expected 26, got {solve(example)}"

    data = get_data(day=11, year=2020)
    print(solve(data))
