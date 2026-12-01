from aocd import get_data

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # N, E, S, W


def solve(data: str) -> int:
    x, y = 0, 0
    d = 0
    visited = {(0, 0)}
    for token in data.strip().split(", "):
        turn = token[0]
        steps = int(token[1:])
        if turn == "R":
            d = (d + 1) % 4
        elif turn == "L":
            d = (d - 1) % 4
        else:
            raise ValueError(f"Unknown turn: {token}")
        dx, dy = DIRS[d]
        for _ in range(steps):
            x += dx
            y += dy
            if (x, y) in visited:
                return abs(x) + abs(y)
            visited.add((x, y))
    raise ValueError("No location visited twice")


if __name__ == "__main__":
    assert solve("R8, R4, R4, R8") == 4
    print(solve(get_data(day=1, year=2016)))
