import numpy as np
from aocd import get_data


def parse_grid(text: str) -> np.ndarray:
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    return np.array([[1 if c == "#" else 0 for c in line] for line in lines], dtype=np.uint8)


def set_corners_on(grid: np.ndarray) -> None:
    grid[0, 0] = 1
    grid[0, -1] = 1
    grid[-1, 0] = 1
    grid[-1, -1] = 1


def step(grid: np.ndarray) -> np.ndarray:
    padded = np.pad(grid, 1, mode="constant", constant_values=0)
    neighbors = (
        padded[:-2, :-2]
        + padded[:-2, 1:-1]
        + padded[:-2, 2:]
        + padded[1:-1, :-2]
        + padded[1:-1, 2:]
        + padded[2:, :-2]
        + padded[2:, 1:-1]
        + padded[2:, 2:]
    )
    nxt = (
        ((grid == 1) & ((neighbors == 2) | (neighbors == 3)))
        | ((grid == 0) & (neighbors == 3))
    ).astype(np.uint8)
    set_corners_on(nxt)
    return nxt


def solve(text: str, steps: int = 100) -> int:
    grid = parse_grid(text)
    set_corners_on(grid)
    for _ in range(steps):
        grid = step(grid)
    return int(grid.sum())


def _test() -> None:
    ex0 = """
.#.#.#
...##.
#....#
..#...
#.#..#
####..
"""
    ex0_stuck = """
##.#.#
...##.
#....#
..#...
#.#..#
####.#
"""
    ex1 = """
#.##.#
####.#
...##.
......
#...#.
#.####
"""
    ex2 = """
#..#.#
#....#
.#.##.
...##.
.#..##
##.###
"""
    ex3 = """
#...##
####.#
..##.#
......
##....
####.#
"""
    ex4 = """
#.####
#....#
...#..
.##...
#.....
#.#..#
"""
    ex5 = """
##.###
.##..#
.##...
.##...
#.#...
##...#
"""
    g = parse_grid(ex0)
    set_corners_on(g)
    assert np.array_equal(g, parse_grid(ex0_stuck))
    for expected in (ex1, ex2, ex3, ex4, ex5):
        g = step(g)
        assert np.array_equal(g, parse_grid(expected))
    assert solve(ex0, steps=5) == 17


if __name__ == "__main__":
    _test()
    data = get_data(day=18, year=2015)
    print(solve(data, steps=100))
