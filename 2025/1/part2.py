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
        if direction == "R":
            zeros += (pos + distance) // 100 - pos // 100
            pos = (pos + distance) % 100
        elif direction == "L":
            zeros += (pos - 1) // 100 - (pos - distance - 1) // 100
            pos = (pos - distance) % 100
        else:
            raise ValueError(f"Unexpected rotation: {line!r}")
    return zeros


def solve_bruteforce(data: str) -> int:
    pos = 50
    zeros = 0
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        step = 1 if line[0] == "R" else -1
        for _ in range(int(line[1:])):
            pos = (pos + step) % 100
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
    assert solve(example) == 6, f"Expected 6, got {solve(example)}"
    assert solve_bruteforce(example) == 6
    assert solve("R1000\n") == 10
    assert solve_bruteforce("R1000\n") == 10
    assert solve("L50\nL100\nR100\nL1\nR1\n") == solve_bruteforce("L50\nL100\nR100\nL1\nR1\n")

    data = get_data(day=1, year=2025)
    ans = solve(data)
    assert ans == solve_bruteforce(data), f"Mismatch: {ans} != {solve_bruteforce(data)}"
    print(ans)
