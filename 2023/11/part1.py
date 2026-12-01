from aocd import get_data


def solve(data: str, expansion: int = 2) -> int:
    grid = data.splitlines()
    rows = len(grid)
    cols = len(grid[0])

    empty_rows = [r for r in range(rows) if "#" not in grid[r]]
    empty_cols = [c for c in range(cols) if all(grid[r][c] != "#" for r in range(rows))]

    row_offset = [0] * rows
    empty_row_set = set(empty_rows)
    acc = 0
    for r in range(rows):
        if r in empty_row_set:
            acc += expansion - 1
        row_offset[r] = acc

    col_offset = [0] * cols
    empty_col_set = set(empty_cols)
    acc = 0
    for c in range(cols):
        if c in empty_col_set:
            acc += expansion - 1
        col_offset[c] = acc

    galaxies = [
        (r + row_offset[r], c + col_offset[c])
        for r in range(rows)
        for c in range(cols)
        if grid[r][c] == "#"
    ]

    def sum_pairwise_1d(coords: list[int]) -> int:
        coords_sorted = sorted(coords)
        n = len(coords_sorted)
        return sum(x * (2 * i - n + 1) for i, x in enumerate(coords_sorted))

    return sum_pairwise_1d([r for r, _ in galaxies]) + sum_pairwise_1d([c for _, c in galaxies])


if __name__ == "__main__":
    example = """...#......
.......#..
#.........
..........
......#...
.#........
.........#
..........
.......#..
#...#....."""
    assert solve(example, 2) == 374, f"Expected 374, got {solve(example, 2)}"

    data = get_data(day=11, year=2023)
    print(solve(data, 2))
