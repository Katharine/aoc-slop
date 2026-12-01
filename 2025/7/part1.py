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

    beams: set[int] = set()
    start_row = 0
    for r, line in enumerate(grid):
        c = line.find("S")
        if c != -1:
            start_row = r
            beams.add(c)
            break

    splits = 0
    for r in range(start_row + 1, rows):
        line = grid[r]
        next_beams: set[int] = set()
        for c in beams:
            if line[c] == "^":
                splits += 1
                if c - 1 >= 0:
                    next_beams.add(c - 1)
                if c + 1 < cols:
                    next_beams.add(c + 1)
            else:
                next_beams.add(c)
        beams = next_beams

    return splits


if __name__ == "__main__":
    assert solve(EXAMPLE) == 21, f"Expected 21, got {solve(EXAMPLE)}"
    data = get_data(day=7, year=2025)
    print(solve(data))
