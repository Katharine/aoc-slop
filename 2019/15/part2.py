from collections import deque
from aocd import get_data

from part1 import DIRS, IntcodeVM, explore


def fill_time(grid: dict[tuple[int, int], int], start: tuple[int, int]) -> int:
    q = deque([(start, 0)])
    seen = {start}
    max_dist = 0
    while q:
        (x, y), d = q.popleft()
        if d > max_dist:
            max_dist = d
        for dx, dy in DIRS.values():
            nxt = (x + dx, y + dy)
            if nxt not in seen and grid.get(nxt, 0) != 0:
                seen.add(nxt)
                q.append((nxt, d + 1))

    open_cells = {pos for pos, st in grid.items() if st != 0}
    assert seen == open_cells, f"Unreached open cells: {len(open_cells - seen)}"
    return max_dist


def solve(data: str) -> int:
    program = [int(x) for x in data.strip().split(",")]
    vm = IntcodeVM(program)
    grid, oxygen_pos = explore(vm.step_io)
    assert oxygen_pos is not None, "Oxygen system not found"
    return fill_time(grid, oxygen_pos)


def _test_example():
    lines = [
        " ##   ",
        "#..## ",
        "#.#..#",
        "#.O.# ",
        " ###  ",
    ]
    grid = {}
    oxy = None
    for y, line in enumerate(lines):
        for x, ch in enumerate(line):
            if ch == "#":
                grid[(x, y)] = 0
            elif ch == ".":
                grid[(x, y)] = 1
            elif ch == "O":
                grid[(x, y)] = 2
                oxy = (x, y)
    assert oxy is not None
    res = fill_time(grid, oxy)
    assert res == 4, f"Expected 4, got {res}"


if __name__ == "__main__":
    _test_example()
    data = get_data(day=15, year=2019)
    print(solve(data))
