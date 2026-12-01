from collections.abc import Iterator
from aocd import get_data


def spiral_sums() -> Iterator[int]:
    grid: dict[tuple[int, int], int] = {(0, 0): 1}
    yield 1

    x, y = 0, 0
    step_len = 1
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    dir_idx = 0

    while True:
        for _ in range(2):
            dx, dy = directions[dir_idx]
            dir_idx = (dir_idx + 1) % 4
            for _ in range(step_len):
                x += dx
                y += dy
                val = sum(
                    grid.get((x + nx, y + ny), 0)
                    for nx in (-1, 0, 1)
                    for ny in (-1, 0, 1)
                    if nx != 0 or ny != 0
                )
                grid[(x, y)] = val
                yield val
        step_len += 1


def solve(target: int) -> int:
    for val in spiral_sums():
        if val > target:
            return val
    raise AssertionError("Unreachable")


if __name__ == "__main__":
    expected_prefix = [
        1, 1, 2, 4, 5, 10, 11, 23, 25, 26, 54, 57,
        59, 122, 133, 142, 147, 304, 330, 351, 362, 747, 806,
    ]
    gen = spiral_sums()
    actual_prefix = [next(gen) for _ in range(len(expected_prefix))]
    assert actual_prefix == expected_prefix, actual_prefix
    assert solve(1) == 2
    assert solve(122) == 133
    assert solve(747) == 806

    data = get_data(day=3, year=2017).strip()
    print(solve(int(data)))
