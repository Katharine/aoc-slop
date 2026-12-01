from aocd import get_data
from part1 import render, simulate

# Standard Advent of Code 5x6 pixel font (4x6 glyphs + 1 spacer column, except Y which is 5 wide).
FONT_5X6: dict[str, str] = {
    ".##..\n#..#.\n#..#.\n####.\n#..#.\n#..#.": "A",
    "###..\n#..#.\n###..\n#..#.\n#..#.\n###..": "B",
    ".##..\n#..#.\n#....\n#....\n#..#.\n.##..": "C",
    "####.\n#....\n###..\n#....\n#....\n####.": "E",
    "####.\n#....\n###..\n#....\n#....\n#....": "F",
    ".##..\n#..#.\n#....\n#.##.\n#..#.\n.###.": "G",
    "#..#.\n#..#.\n####.\n#..#.\n#..#.\n#..#.": "H",
    ".###.\n..#..\n..#..\n..#..\n..#..\n.###.": "I",
    "..##.\n...#.\n...#.\n...#.\n#..#.\n.##..": "J",
    "#..#.\n#.#..\n##...\n#.#..\n#.#..\n#..#.": "K",
    "#....\n#....\n#....\n#....\n#....\n####.": "L",
    ".##..\n#..#.\n#..#.\n#..#.\n#..#.\n.##..": "O",
    "###..\n#..#.\n#..#.\n###..\n#....\n#....": "P",
    "###..\n#..#.\n#..#.\n###..\n#.#..\n#..#.": "R",
    ".###.\n#....\n#....\n.##..\n...#.\n###..": "S",
    "#..#.\n#..#.\n#..#.\n#..#.\n#..#.\n.##..": "U",
    "#...#\n#...#\n.#.#.\n..#..\n..#..\n..#..": "Y",
    "####.\n...#.\n..#..\n.#...\n#....\n####.": "Z",
}


def decode(grid: list[list[bool]], char_width: int = 5) -> str:
    height = len(grid)
    width = len(grid[0])
    assert width % char_width == 0
    chars: list[str] = []
    for x0 in range(0, width, char_width):
        glyph = "\n".join(
            "".join("#" if grid[y][x] else "." for x in range(x0, x0 + char_width))
            for y in range(height)
        )
        chars.append(FONT_5X6.get(glyph, "?"))
    return "".join(chars)


def solve(instructions: str, width: int = 50, height: int = 6) -> str:
    grid = simulate(instructions, width=width, height=height)
    return decode(grid)


if __name__ == "__main__":
    data = get_data(day=8, year=2016)
    grid = simulate(data)
    print(render(grid))
    print(decode(grid))
