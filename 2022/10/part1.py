from aocd import get_data


def simulate(data: str) -> list[int]:
    """Return 1-indexed list of X values during each cycle (index 0 unused)."""
    x = 1
    cycles = [0]
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        if line == "noop":
            cycles.append(x)
        else:
            _, v = line.split()
            cycles.append(x)
            cycles.append(x)
            x += int(v)
    return cycles


def solve(data: str) -> int:
    cycles = simulate(data)
    return sum(c * cycles[c] for c in (20, 60, 100, 140, 180, 220))


if __name__ == "__main__":
    small = "noop\naddx 3\naddx -5"
    assert simulate(small)[1:] == [1, 1, 1, 4, 4]

    example = """addx 15
addx -11
addx 6
addx -3
addx 5
addx -1
addx -8
addx 13
addx 4
noop
addx -1
addx 5
addx -1
addx 5
addx -1
addx 5
addx -1
addx 5
addx -1
addx -35
addx 1
addx 24
addx -19
addx 1
addx 16
addx -11
noop
noop
addx 21
addx -15
noop
noop
addx -3
addx 9
addx 1
addx -3
addx 8
addx 1
addx 5
noop
noop
noop
noop
noop
addx -36
noop
addx 1
addx 7
noop
noop
noop
addx 2
addx 6
noop
noop
noop
noop
noop
addx 1
noop
noop
addx 7
addx 1
noop
addx -13
addx 13
addx 7
noop
addx 1
addx -33
noop
noop
noop
addx 2
noop
noop
noop
addx 8
noop
addx -1
addx 2
addx 1
noop
addx 17
addx -9
addx 1
addx 1
addx -3
addx 11
noop
noop
addx 1
noop
addx 1
noop
noop
addx -13
addx -19
addx 1
addx 3
addx 26
addx -30
addx 12
addx -1
addx 3
addx 1
noop
noop
noop
addx -9
addx 18
addx 1
addx 2
noop
noop
addx 9
noop
noop
noop
addx -1
addx 2
addx -37
addx 1
addx 3
noop
addx 15
addx -21
addx 22
addx -6
addx 1
noop
addx 2
addx 1
noop
addx -10
noop
noop
addx 20
addx 1
addx 2
addx 2
addx -6
addx -11
noop
noop
noop"""
    ex_cycles = simulate(example)
    assert [ex_cycles[c] for c in (20, 60, 100, 140, 180, 220)] == [21, 19, 18, 21, 16, 18]
    assert solve(example) == 13140

    data = get_data(day=10, year=2022)
    print(solve(data))
