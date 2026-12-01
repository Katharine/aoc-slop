from aocd import get_data


def simulate(data: str) -> list[int]:
    """Return 0-indexed list of X values during each cycle."""
    x = 1
    cycles = []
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


def render_crt(data: str) -> str:
    cycles = simulate(data)
    rows = []
    for row in range(6):
        chars = []
        for col in range(40):
            x = cycles[row * 40 + col]
            chars.append("#" if abs(col - x) <= 1 else ".")
        rows.append("".join(chars))
    return "\n".join(rows)


if __name__ == "__main__":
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
    expected_example = "\n".join([
        "##..##..##..##..##..##..##..##..##..##..",
        "###...###...###...###...###...###...###.",
        "####....####....####....####....####....",
        "#####.....#####.....#####.....#####.....",
        "######......######......######......####",
        "#######.......#######.......#######.....",
    ])
    assert render_crt(example) == expected_example

    data = get_data(day=10, year=2022)
    screen = render_crt(data)
    print(screen)
    print()
    for i in range(8):
        print(f"Letter {i + 1}:")
        for line in screen.splitlines():
            print("  " + line[i * 5 : i * 5 + 4].replace(".", " "))
