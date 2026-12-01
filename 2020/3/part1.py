from aocd import get_data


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
    return count_trees(grid, right=3, down=1)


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
    assert solve(example) == 7

    data = get_data(day=3, year=2020)
    print(solve(data))
