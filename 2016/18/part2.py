from aocd import get_data


def count_safe_tiles(first_row: str, num_rows: int) -> int:
    width = len(first_row)
    mask = (1 << width) - 1
    row = 0
    for ch in first_row:
        row = (row << 1) | (1 if ch == "^" else 0)

    traps = 0
    for _ in range(num_rows):
        traps += row.bit_count()
        row = ((row << 1) ^ (row >> 1)) & mask
    return width * num_rows - traps


def solve(data: str, num_rows: int = 400000) -> int:
    return count_safe_tiles(data.strip(), num_rows)


if __name__ == "__main__":
    assert count_safe_tiles("..^^.", 3) == 6
    assert count_safe_tiles(".^^.^.^^^^", 10) == 38

    data = get_data(day=18, year=2016)
    assert solve(data, 40) == 1974
    print(solve(data, 400000))
