from aocd import get_data

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # N, E, S, W


def solve(data: str) -> int:
    x, y = 0, 0
    d = 0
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
        x += dx * steps
        y += dy * steps
    return abs(x) + abs(y)


if __name__ == "__main__":
    assert solve("R2, L3") == 5
    assert solve("R2, R2, R2") == 2
    assert solve("R5, L5, R5, R3") == 12
    print(solve(get_data(day=1, year=2016)))
