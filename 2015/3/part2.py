from aocd import get_data

DIRS = {
    "^": (0, 1),
    "v": (0, -1),
    ">": (1, 0),
    "<": (-1, 0),
}


def solve(data: str) -> int:
    positions = [[0, 0], [0, 0]]
    visited = {(0, 0)}
    for i, ch in enumerate(data.strip()):
        dx, dy = DIRS[ch]
        pos = positions[i % 2]
        pos[0] += dx
        pos[1] += dy
        visited.add((pos[0], pos[1]))
    return len(visited)


if __name__ == "__main__":
    assert solve("^v") == 3
    assert solve("^>v<") == 3
    assert solve("^v^v^v^v^v") == 11

    data = get_data(day=3, year=2015)
    print(solve(data))
