from aocd import get_data


def power_level(x: int, y: int, serial: int) -> int:
    rack_id = x + 10
    power = (rack_id * y + serial) * rack_id
    return (power // 100) % 10 - 5


def build_sat(serial: int, size: int = 300) -> list[list[int]]:
    sat = [[0] * (size + 1) for _ in range(size + 1)]
    for y in range(1, size + 1):
        row_sum = 0
        for x in range(1, size + 1):
            row_sum += power_level(x, y, serial)
            sat[y][x] = sat[y - 1][x] + row_sum
    return sat


def best_square(serial: int, k: int = 3, size: int = 300) -> tuple[int, int, int]:
    sat = build_sat(serial, size)
    best_total = -10**9
    best_x = 1
    best_y = 1
    for y in range(1, size - k + 2):
        y2 = y + k - 1
        for x in range(1, size - k + 2):
            x2 = x + k - 1
            total = sat[y2][x2] - sat[y - 1][x2] - sat[y2][x - 1] + sat[y - 1][x - 1]
            if total > best_total:
                best_total = total
                best_x = x
                best_y = y
    return best_x, best_y, best_total


def solve(data: str) -> str:
    serial = int(data.strip())
    x, y, _ = best_square(serial, 3)
    return f"{x},{y}"


def _test() -> None:
    assert power_level(3, 5, 8) == 4
    assert power_level(122, 79, 57) == -5
    assert power_level(217, 196, 39) == 0
    assert power_level(101, 153, 71) == 4
    assert best_square(18, 3) == (33, 45, 29)
    assert best_square(42, 3) == (21, 61, 30)


if __name__ == "__main__":
    _test()
    data = get_data(day=11, year=2018)
    print(solve(data))
