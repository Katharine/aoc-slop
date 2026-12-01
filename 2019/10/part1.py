from math import gcd
from aocd import get_data


def parse_asteroids(data: str) -> list[tuple[int, int]]:
    asteroids = []
    for y, line in enumerate(data.strip().splitlines()):
        for x, ch in enumerate(line.strip()):
            if ch == "#":
                asteroids.append((x, y))
    return asteroids


def find_best_station(data: str) -> tuple[tuple[int, int], int]:
    asteroids = parse_asteroids(data)
    best_loc = (-1, -1)
    best_count = -1
    for x1, y1 in asteroids:
        dirs = set()
        for x2, y2 in asteroids:
            if x1 == x2 and y1 == y2:
                continue
            dx = x2 - x1
            dy = y2 - y1
            g = gcd(dx, dy)
            dirs.add((dx // g, dy // g))
        if len(dirs) > best_count:
            best_count = len(dirs)
            best_loc = (x1, y1)
    return best_loc, best_count


def solve(data: str) -> int:
    _, count = find_best_station(data)
    return count


def _test() -> None:
    examples = [
        (
            """\
.#..#
.....
#####
....#
...##""",
            (3, 4),
            8,
        ),
        (
            """\
......#.#.
#..#.#....
..#######.
.#.#.###..
.#..#.....
..#....#.#
#..#....#.
.##.#..###
##...#..#.
.#....####""",
            (5, 8),
            33,
        ),
        (
            """\
#.#...#.#.
.###....#.
.#....#...
##.#.#.#.#
....#.#.#.
.##..###.#
..#...##..
..##....##
......#...
.####.###.""",
            (1, 2),
            35,
        ),
        (
            """\
.#..#..###
####.###.#
....###.#.
..###.##.#
##.##.#.#.
....###..#
..#.#..#.#
#..#.#.###
.##...##.#
.....#.#..""",
            (6, 3),
            41,
        ),
        (
            """\
.#..##.###...#######
##.############..##.
.#.######.########.#
.###.#######.####.#.
#####.##.#.##.###.##
..#####..#.#########
####################
#.####....###.#.#.##
##.#################
#####.##.###..####..
..######..##.#######
####.##.####...##..#
.#####..#.######.###
##...#.##########...
#.##########.#######
.####.#.###.###.#.##
....##.##.###..#####
.#.#.###########.###
#.#.#.#####.####.###
###.##.####.##.#..##""",
            (11, 13),
            210,
        ),
    ]
    for i, (grid, expected_loc, expected_count) in enumerate(examples, 1):
        loc, count = find_best_station(grid)
        assert loc == expected_loc and count == expected_count, (
            f"Example {i} failed: got {loc}, {count}; expected {expected_loc}, {expected_count}"
        )


if __name__ == "__main__":
    _test()
    data = get_data(day=10, year=2019)
    loc, count = find_best_station(data)
    print(f"Best station: {loc}, detected: {count}")
    print(count)
