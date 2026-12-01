from aocd import get_data

DIRS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]


def solve(data: str) -> int:
    grid = [line.strip() for line in data.strip().splitlines()]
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
            idx = seat_idx.get((nr, nc))
            if idx is not None:
                nbrs.append(idx)
        neighbors.append(nbrs)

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
                if occ >= 4:
                    new_state[i] = 0
                    changed = True
        if not changed:
            break
        state = new_state

    return sum(state)


if __name__ == "__main__":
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
    assert solve(example) == 37, f"Expected 37, got {solve(example)}"

    data = get_data(day=11, year=2020)
    print(solve(data))
