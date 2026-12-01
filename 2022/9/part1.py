from aocd import get_data

DIRS = {
    "R": (1, 0),
    "L": (-1, 0),
    "U": (0, 1),
    "D": (0, -1),
}


def sign(n: int) -> int:
    return (n > 0) - (n < 0)


def solve(data: str) -> int:
    hx = hy = tx = ty = 0
    visited = {(0, 0)}

    for line in data.splitlines():
        if not line.strip():
            continue
        direction, steps_str = line.split()
        dx, dy = DIRS[direction]
        for _ in range(int(steps_str)):
            hx += dx
            hy += dy
            if max(abs(hx - tx), abs(hy - ty)) > 1:
                tx += sign(hx - tx)
                ty += sign(hy - ty)
                visited.add((tx, ty))

    return len(visited)


if __name__ == "__main__":
    example = """R 4
U 4
L 3
D 1
R 4
D 1
L 5
R 2"""
    assert solve(example) == 13, f"Expected 13, got {solve(example)}"

    data = get_data(day=9, year=2022)
    print(solve(data))
