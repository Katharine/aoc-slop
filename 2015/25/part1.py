import re
from aocd import get_data

FIRST_CODE = 20151125
MULTIPLIER = 252533
MODULUS = 33554393


def code_index(row: int, col: int) -> int:
    diag = row + col - 1
    return (diag - 1) * diag // 2 + col


def code_at(row: int, col: int) -> int:
    idx = code_index(row, col)
    return (FIRST_CODE * pow(MULTIPLIER, idx - 1, MODULUS)) % MODULUS


def parse_input(data: str) -> tuple[int, int]:
    match = re.search(r"row\s+(\d+),\s+column\s+(\d+)", data)
    if not match:
        raise ValueError(f"Could not parse row/column from input: {data!r}")
    return int(match.group(1)), int(match.group(2))


def solve(data: str) -> int:
    row, col = parse_input(data)
    return code_at(row, col)


def test_examples() -> None:
    assert code_index(4, 2) == 12
    assert code_index(1, 5) == 15

    expected_grid = [
        [20151125, 18749137, 17289845, 30943339, 10071777, 33511524],
        [31916031, 21629792, 16929656,  7726640, 15514188,  4041754],
        [16080970,  8057251,  1601130,  7981243, 11661866, 16474243],
        [24592653, 32451966, 21345942,  9380097, 10600672, 31527494],
        [   77061, 17552253, 28094349,  6899651,  9250759, 31663883],
        [33071741,  6796745, 25397450, 24659492,  1534922, 27995004],
    ]
    for r, row_vals in enumerate(expected_grid, start=1):
        for c, expected in enumerate(row_vals, start=1):
            actual = code_at(r, c)
            assert actual == expected, f"Mismatch at ({r}, {c}): {actual} != {expected}"


if __name__ == "__main__":
    test_examples()
    data = get_data(day=25, year=2015)
    print(solve(data))
