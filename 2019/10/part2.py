from collections import defaultdict, deque
from fractions import Fraction
from math import gcd
from aocd import get_data

from part1 import find_best_station, parse_asteroids


def direction_key(direction: tuple[int, int]) -> tuple[int, Fraction]:
    dx, dy = direction
    if dx == 0 and dy < 0:
        return (0, Fraction(0))
    if dx > 0:
        return (1, Fraction(dy, dx))
    if dx == 0 and dy > 0:
        return (2, Fraction(0))
    return (3, Fraction(dy, dx))


def vaporization_order(
    asteroids: list[tuple[int, int]], station: tuple[int, int]
) -> list[tuple[int, int]]:
    sx, sy = station
    by_dir: dict[tuple[int, int], list[tuple[int, tuple[int, int]]]] = defaultdict(list)
    for x, y in asteroids:
        if (x, y) == station:
            continue
        dx = x - sx
        dy = y - sy
        g = gcd(dx, dy)
        by_dir[(dx // g, dy // g)].append((g, (x, y)))

    sorted_dirs = sorted(by_dir.keys(), key=direction_key)
    queues = [
        deque(pos for _, pos in sorted(by_dir[d], key=lambda item: item[0]))
        for d in sorted_dirs
    ]

    order: list[tuple[int, int]] = []
    while queues:
        next_queues = []
        for q in queues:
            order.append(q.popleft())
            if q:
                next_queues.append(q)
        queues = next_queues
    return order


def solve(data: str, target_index: int = 200) -> int:
    station, _ = find_best_station(data)
    asteroids = parse_asteroids(data)
    order = vaporization_order(asteroids, station)
    x, y = order[target_index - 1]
    return x * 100 + y


def _test() -> None:
    small = """\
.#....#####...#..
##...##.#####..##
##...#...#.#####.
..#.....X...###..
..#.#.....#....##"""
    small_asteroids = []
    small_station = (-1, -1)
    for y, line in enumerate(small.splitlines()):
        for x, ch in enumerate(line):
            if ch == "#":
                small_asteroids.append((x, y))
            elif ch == "X":
                small_station = (x, y)
    small_order = vaporization_order(small_asteroids, small_station)
    assert small_order[:9] == [
        (8, 1),
        (9, 0),
        (9, 1),
        (10, 0),
        (9, 2),
        (11, 1),
        (12, 1),
        (11, 2),
        (15, 1),
    ], f"Small example failed: {small_order[:9]}"
    assert small_order[-1] == (14, 3), f"Small example last failed: {small_order[-1]}"

    large = """\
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
###.##.####.##.#..##"""
    station, count = find_best_station(large)
    assert station == (11, 13) and count == 210
    order = vaporization_order(parse_asteroids(large), station)
    expected = {
        1: (11, 12),
        2: (12, 1),
        3: (12, 2),
        10: (12, 8),
        20: (16, 0),
        50: (16, 9),
        100: (10, 16),
        199: (9, 6),
        200: (8, 2),
        201: (10, 9),
        299: (11, 1),
    }
    for idx, pos in expected.items():
        assert order[idx - 1] == pos, f"Large example #{idx}: got {order[idx - 1]}, expected {pos}"
    assert len(order) == 299
    assert solve(large) == 802


if __name__ == "__main__":
    _test()
    data = get_data(day=10, year=2019)
    station, _ = find_best_station(data)
    order = vaporization_order(parse_asteroids(data), station)
    pos = order[199]
    ans = pos[0] * 100 + pos[1]
    print(f"Station: {station}, 200th vaporized: {pos}, answer: {ans}")
    print(ans)
