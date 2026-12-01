from aocd import get_data


def solve(data: str, bursts: int = 10_000_000, size: int = 2048) -> int:
    lines = data.splitlines()
    rows = len(lines)
    cols = len(lines[0])

    grid = bytearray(size * size)
    # Mark borders with sentinel 4 so out-of-bounds is detected with zero overhead
    for i in range(size):
        grid[i] = 4
        grid[(size - 1) * size + i] = 4
        grid[i * size] = 4
        grid[i * size + (size - 1)] = 4

    r0 = size // 2 - rows // 2
    c0 = size // 2 - cols // 2
    for r, line in enumerate(lines):
        base = (r0 + r) * size + c0
        for c, ch in enumerate(line):
            if ch == "#":
                grid[base + c] = 2

    pos = (size // 2) * size + (size // 2)
    # Directions: up, right, down, left
    steps = (-size, 1, size, -1)
    d = 0
    infections = 0

    for _ in range(bursts):
        s = grid[pos]
        if s == 0:
            d = (d - 1) & 3
            grid[pos] = 1
        elif s == 1:
            grid[pos] = 2
            infections += 1
        elif s == 2:
            d = (d + 1) & 3
            grid[pos] = 3
        elif s == 3:
            d = (d + 2) & 3
            grid[pos] = 0
        else:
            raise RuntimeError(f"Grid boundary hit (size={size}); increase size")
        pos += steps[d]

    return infections


if __name__ == "__main__":
    example = "..#\n#..\n..."
    assert solve(example, 100) == 26
    assert solve(example, 10_000_000) == 2511944

    data = get_data(day=22, year=2017)
    print(solve(data))
