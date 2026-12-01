import numpy as np
from aocd import get_data


def parse(data: str) -> tuple[np.ndarray, np.ndarray]:
    algo_part, image_part = data.strip().split("\n\n")
    algo_str = "".join(line.strip() for line in algo_part.splitlines())
    assert len(algo_str) == 512, f"Expected 512 algo chars, got {len(algo_str)}"
    algo = np.fromiter((1 if ch == "#" else 0 for ch in algo_str), dtype=np.uint8)
    grid = np.array(
        [[1 if ch == "#" else 0 for ch in line.strip()] for line in image_part.splitlines()],
        dtype=np.uint8,
    )
    return algo, grid


def enhance(algo: np.ndarray, grid: np.ndarray, steps: int) -> tuple[np.ndarray, int]:
    bg = 0
    for _ in range(steps):
        padded = np.pad(grid, pad_width=2, mode="constant", constant_values=bg)
        h, w = grid.shape
        idx = (
            (padded[0 : h + 2, 0 : w + 2].astype(np.uint16) << 8)
            | (padded[0 : h + 2, 1 : w + 3].astype(np.uint16) << 7)
            | (padded[0 : h + 2, 2 : w + 4].astype(np.uint16) << 6)
            | (padded[1 : h + 3, 0 : w + 2].astype(np.uint16) << 5)
            | (padded[1 : h + 3, 1 : w + 3].astype(np.uint16) << 4)
            | (padded[1 : h + 3, 2 : w + 4].astype(np.uint16) << 3)
            | (padded[2 : h + 4, 0 : w + 2].astype(np.uint16) << 2)
            | (padded[2 : h + 4, 1 : w + 3].astype(np.uint16) << 1)
            | padded[2 : h + 4, 2 : w + 4].astype(np.uint16)
        )
        grid = algo[idx]
        bg = int(algo[511 if bg else 0])
    return grid, bg


def solve(data: str, steps: int = 50) -> int:
    algo, grid = parse(data)
    grid, bg = enhance(algo, grid, steps)
    assert bg == 0, "Infinite number of lit pixels!"
    return int(grid.sum())


EXAMPLE = """\
..#.#..#####.#.#.#.###.##.....###.##.#..###.####..#####..#....#..#..##..##
#..######.###...####..#..#####..##..#.#####...##.#.#..#.##..#.#......#.###
.######.###.####...#.##.##..#..#..#####.....#.#....###..#.##......#.....#.
.#..#..##..#...##.######.####.####.#.#...#.......#..#.#.#...####.##.#.....
.#..#...##.#.##..#...##.#.##..###.#......#.#.......#.#.#.####.###.##...#..
...####.#..#..#.##.#....##..#.####....##...##..#...#......#.#.......#.....
..##..####..#...#.#.#...##..#.#..###..#####........#..####......#..#

#..#.
#....
##..#
..#..
..###
"""


if __name__ == "__main__":
    assert solve(EXAMPLE, 50) == 3351
    data = get_data(day=20, year=2021)
    print(solve(data, 50))
