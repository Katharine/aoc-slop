from aocd import get_data

HEX_DIRS = {
    "0": (1, 0),   # R
    "1": (0, 1),   # D
    "2": (-1, 0),  # L
    "3": (0, -1),  # U
}


def solve(data: str) -> int:
    x, y = 0, 0
    area2 = 0
    boundary = 0
    for line in data.splitlines():
        if not line.strip():
            continue
        _, _, color = line.split()
        hex_code = color.strip("(#)")
        n = int(hex_code[:5], 16)
        dx, dy = HEX_DIRS[hex_code[5]]
        nx, ny = x + dx * n, y + dy * n
        area2 += x * ny - nx * y
        boundary += n
        x, y = nx, ny
    assert (x, y) == (0, 0), f"Loop did not close: {(x, y)}"
    return (abs(area2) + boundary) // 2 + 1


if __name__ == "__main__":
    example = """R 6 (#70c710)
D 5 (#0dc571)
L 2 (#5713f0)
D 2 (#d2c081)
R 2 (#59c680)
D 2 (#411b91)
L 5 (#8ceee2)
U 2 (#caa173)
L 1 (#1b58a2)
U 2 (#caa171)
R 2 (#7807d2)
U 3 (#a77fa3)
L 2 (#015232)
U 2 (#7a21e3)"""
    assert solve(example) == 952408144115, solve(example)
    data = get_data(day=18, year=2023)
    print(solve(data))
