from aocd import get_data

DIRS = {
    "^": (0, 1),
    "v": (0, -1),
    ">": (1, 0),
    "<": (-1, 0),
}


def solve(data: str) -> int:
    x, y = 0, 0
    visited = {(x, y)}
    for ch in data.strip():
        dx, dy = DIRS[ch]
        x += dx
        y += dy
        visited.add((x, y))
    return len(visited)


if __name__ == "__main__":
    assert solve(">") == 2
    assert solve("^>v<") == 4
    assert solve("^v^v^v^v^v") == 2

    data = get_data(day=3, year=2015)
    print(solve(data))
