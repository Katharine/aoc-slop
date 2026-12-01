from aocd import get_data


def solve(data: str, bursts: int = 10000) -> int:
    lines = data.splitlines()
    rows = len(lines)
    cols = len(lines[0])
    infected = {
        (r, c)
        for r, line in enumerate(lines)
        for c, ch in enumerate(line)
        if ch == "#"
    }

    r, c = rows // 2, cols // 2
    # Directions: up, right, down, left
    dirs = [(-1, 0), (0, 1), (1, 0), (0, -1)]
    d = 0
    infections = 0

    for _ in range(bursts):
        pos = (r, c)
        if pos in infected:
            d = (d + 1) % 4
            infected.remove(pos)
        else:
            d = (d - 1) % 4
            infected.add(pos)
            infections += 1
        dr, dc = dirs[d]
        r += dr
        c += dc

    return infections


if __name__ == "__main__":
    example = "..#\n#..\n..."
    assert solve(example, 7) == 5
    assert solve(example, 70) == 41
    assert solve(example, 10000) == 5587

    data = get_data(day=22, year=2017)
    print(solve(data))
