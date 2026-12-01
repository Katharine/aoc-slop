import math

from aocd import get_data

SLOPES = [
    (1, 1),
    (3, 1),
    (5, 1),
    (7, 1),
    (1, 2),
]


def count_trees(grid: list[str], right: int, down: int) -> int:
    width = len(grid[0])
    trees = 0
    r, c = 0, 0
    while r < len(grid):
        if grid[r][c] == "#":
            trees += 1
        r += down
        c = (c + right) % width
    return trees


def solve(data: str) -> int:
    grid = [line for line in data.splitlines() if line]
    return math.prod(count_trees(grid, right, down) for right, down in SLOPES)


if __name__ == "__main__":
    example = """\
..##.......
#...#...#..
.#....#..#.
..#.#...#.#
.#...##..#.
..#.##.....
.#.#.#....#
.#........#
#.##...#...
#...##....#
.#..#...#.#"""
    example_grid = example.splitlines()
    assert [count_trees(example_grid, r, d) for r, d in SLOPES] == [2, 7, 3, 4, 2]
    assert solve(example) == 336

    data = get_data(day=3, year=2020)
    print(solve(data))
