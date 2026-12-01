from aocd import get_data

DIRS = {
    "R": (1, 0),
    "L": (-1, 0),
    "U": (0, 1),
    "D": (0, -1),
}


def trace_wire(path: str) -> set[tuple[int, int]]:
    x, y = 0, 0
    visited: set[tuple[int, int]] = set()
    for move in path.strip().split(","):
        dx, dy = DIRS[move[0]]
        dist = int(move[1:])
        for _ in range(dist):
            x += dx
            y += dy
            visited.add((x, y))
    return visited


def solve(data: str) -> int:
    lines = data.strip().splitlines()
    w1 = trace_wire(lines[0])
    w2 = trace_wire(lines[1])
    intersections = (w1 & w2) - {(0, 0)}
    return min(abs(x) + abs(y) for x, y in intersections)


if __name__ == "__main__":
    assert solve("R8,U5,L5,D3\nU7,R6,D4,L4") == 6
    assert (
        solve(
            "R75,D30,R83,U83,L12,D49,R71,U7,L72\n"
            "U62,R66,U55,R34,D71,R55,D58,R83"
        )
        == 159
    )
    assert (
        solve(
            "R98,U47,R26,D63,R33,U87,L62,D20,R33,U53,R51\n"
            "U98,R91,D20,R16,D67,R40,U7,R15,U6,R7"
        )
        == 135
    )

    data = get_data(day=3, year=2019)
    print(solve(data))
