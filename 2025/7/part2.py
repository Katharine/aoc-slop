from collections import defaultdict
from aocd import get_data

EXAMPLE = """\
.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
...............
"""


def solve(data: str) -> int:
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0])

    timelines: dict[int, int] = defaultdict(int)
    start_row = 0
    for r, line in enumerate(grid):
        c = line.find("S")
        if c != -1:
            start_row = r
            timelines[c] = 1
            break

    exited = 0
    for r in range(start_row + 1, rows):
        line = grid[r]
        next_timelines: dict[int, int] = defaultdict(int)
        for c, count in timelines.items():
            if line[c] == "^":
                if c - 1 >= 0:
                    next_timelines[c - 1] += count
                else:
                    exited += count
                if c + 1 < cols:
                    next_timelines[c + 1] += count
                else:
                    exited += count
            else:
                next_timelines[c] += count
        timelines = next_timelines

    return exited + sum(timelines.values())


if __name__ == "__main__":
    assert solve(EXAMPLE) == 40, f"Expected 40, got {solve(EXAMPLE)}"
    data = get_data(day=7, year=2025)
    print(solve(data))
