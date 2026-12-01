import re
from aocd import get_data


def simulate(instructions: str, width: int = 50, height: int = 6) -> list[list[bool]]:
    grid = [[False] * width for _ in range(height)]
    for raw_line in instructions.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if m := re.fullmatch(r"rect (\d+)x(\d+)", line):
            a, b = int(m.group(1)), int(m.group(2))
            for y in range(b):
                for x in range(a):
                    grid[y][x] = True
        elif m := re.fullmatch(r"rotate row y=(\d+) by (\d+)", line):
            y, shift = int(m.group(1)), int(m.group(2)) % width
            grid[y] = grid[y][-shift:] + grid[y][:-shift] if shift else grid[y]
        elif m := re.fullmatch(r"rotate column x=(\d+) by (\d+)", line):
            x, shift = int(m.group(1)), int(m.group(2)) % height
            col = [grid[y][x] for y in range(height)]
            if shift:
                col = col[-shift:] + col[:-shift]
            for y in range(height):
                grid[y][x] = col[y]
        else:
            raise ValueError(f"Unrecognized instruction: {line!r}")
    return grid


def render(grid: list[list[bool]]) -> str:
    return "\n".join("".join("#" if cell else "." for cell in row) for row in grid)


def solve(instructions: str, width: int = 50, height: int = 6) -> int:
    grid = simulate(instructions, width=width, height=height)
    return sum(cell for row in grid for cell in row)


def _test() -> None:
    example = "\n".join(
        [
            "rect 3x2",
            "rotate column x=1 by 1",
            "rotate row y=0 by 4",
            "rotate column x=1 by 1",
        ]
    )
    expected = "\n".join(
        [
            ".#..#.#",
            "#.#....",
            ".#.....",
        ]
    )
    grid = simulate(example, width=7, height=3)
    assert render(grid) == expected, f"Got:\n{render(grid)}\nExpected:\n{expected}"
    assert solve(example, width=7, height=3) == 6


if __name__ == "__main__":
    _test()
    data = get_data(day=8, year=2016)
    print(solve(data))
