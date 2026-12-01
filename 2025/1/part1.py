from aocd import get_data


def solve(data: str) -> int:
    pos = 50
    zeros = 0
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        direction = line[0]
        distance = int(line[1:])
        if direction == "L":
            pos = (pos - distance) % 100
        elif direction == "R":
            pos = (pos + distance) % 100
        else:
            raise ValueError(f"Unexpected rotation: {line!r}")
        if pos == 0:
            zeros += 1
    return zeros


if __name__ == "__main__":
    example = """\
L68
L30
R48
L5
R60
L55
L1
L99
R14
L82
"""
    assert solve(example) == 3, f"Expected 3, got {solve(example)}"
    data = get_data(day=1, year=2025)
    print(solve(data))
