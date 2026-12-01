from aocd import get_data

DIRS = {
    "R": (1, 0),
    "L": (-1, 0),
    "U": (0, 1),
    "D": (0, -1),
}


def trace_wire(path: str) -> dict[tuple[int, int], int]:
    x, y = 0, 0
    steps = 0
    visited: dict[tuple[int, int], int] = {}
    for move in path.strip().split(","):
        dx, dy = DIRS[move[0]]
        dist = int(move[1:])
        for _ in range(dist):
            x += dx
            y += dy
            steps += 1
            if (x, y) not in visited:
                visited[(x, y)] = steps
    return visited


def solve(data: str) -> int:
    lines = data.strip().splitlines()
    w1 = trace_wire(lines[0])
    w2 = trace_wire(lines[1])
    intersections = (w1.keys() & w2.keys()) - {(0, 0)}
    return min(w1[p] + w2[p] for p in intersections)


if __name__ == "__main__":
    assert solve("R8,U5,L5,D3\nU7,R6,D4,L4") == 30
    assert (
        solve(
            "R75,D30,R83,U83,L12,D49,R71,U7,L72\n"
            "U62,R66,U55,R34,D71,R55,D58,R83"
        )
        == 610
    )
    assert (
        solve(
            "R98,U47,R26,D63,R33,U87,L62,D20,R33,U53,R51\n"
            "U98,R91,D20,R16,D67,R40,U7,R15,U6,R7"
        )
        == 410
    )

    data = get_data(day=3, year=2019)
    print(solve(data))
