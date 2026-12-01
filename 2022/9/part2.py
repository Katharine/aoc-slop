from aocd import get_data

DIRS = {
    "R": (1, 0),
    "L": (-1, 0),
    "U": (0, 1),
    "D": (0, -1),
}


def sign(n: int) -> int:
    return (n > 0) - (n < 0)


def solve(data: str, num_knots: int = 10) -> int:
    knots = [[0, 0] for _ in range(num_knots)]
    visited = {(0, 0)}

    for line in data.splitlines():
        if not line.strip():
            continue
        direction, steps_str = line.split()
        dx, dy = DIRS[direction]
        for _ in range(int(steps_str)):
            knots[0][0] += dx
            knots[0][1] += dy
            for i in range(1, num_knots):
                px, py = knots[i - 1]
                cx, cy = knots[i]
                if max(abs(px - cx), abs(py - cy)) > 1:
                    knots[i][0] += sign(px - cx)
                    knots[i][1] += sign(py - cy)
                else:
                    break
            visited.add((knots[-1][0], knots[-1][1]))

    return len(visited)


if __name__ == "__main__":
    example1 = """R 4
U 4
L 3
D 1
R 4
D 1
L 5
R 2"""
    assert solve(example1, 10) == 1, f"Expected 1, got {solve(example1, 10)}"

    example2 = """R 5
U 8
L 8
D 3
R 17
D 10
L 25
U 20"""
    assert solve(example2, 10) == 36, f"Expected 36, got {solve(example2, 10)}"

    data = get_data(day=9, year=2022)
    print(solve(data, 10))
