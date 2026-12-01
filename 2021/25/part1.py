import numpy as np
from aocd import get_data


def parse(data: str) -> tuple[np.ndarray, np.ndarray]:
    lines = data.splitlines()
    grid = np.array([list(line) for line in lines])
    return grid == ">", grid == "v"


def step_once(east: np.ndarray, south: np.ndarray) -> tuple[np.ndarray, np.ndarray, bool]:
    empty = ~(east | south)
    can_move_e = east & np.roll(empty, -1, axis=1)
    moved_e = bool(can_move_e.any())
    if moved_e:
        east = (east & ~can_move_e) | np.roll(can_move_e, 1, axis=1)

    empty = ~(east | south)
    can_move_s = south & np.roll(empty, -1, axis=0)
    moved_s = bool(can_move_s.any())
    if moved_s:
        south = (south & ~can_move_s) | np.roll(can_move_s, 1, axis=0)

    return east, south, moved_e or moved_s


def render(east: np.ndarray, south: np.ndarray) -> str:
    h, w = east.shape
    rows = []
    for r in range(h):
        row = []
        for c in range(w):
            if east[r, c]:
                row.append(">")
            elif south[r, c]:
                row.append("v")
            else:
                row.append(".")
        rows.append("".join(row))
    return "\n".join(rows)


def solve(data: str) -> int:
    east, south = parse(data)
    step = 0
    while True:
        step += 1
        east, south, moved = step_once(east, south)
        if not moved:
            return step


if __name__ == "__main__":
    data = get_data(day=25, year=2021)
    print(solve(data))
