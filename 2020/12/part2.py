from aocd import get_data


def solve(data: str) -> int:
    pos = 0 + 0j
    waypoint = 10 + 1j
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        action, value = line[0], int(line[1:])
        if action == "N":
            waypoint += 1j * value
        elif action == "S":
            waypoint -= 1j * value
        elif action == "E":
            waypoint += value
        elif action == "W":
            waypoint -= value
        elif action == "L":
            assert value % 90 == 0, f"Unexpected turn angle: {value}"
            waypoint *= 1j ** (value // 90)
        elif action == "R":
            assert value % 90 == 0, f"Unexpected turn angle: {value}"
            waypoint *= (-1j) ** (value // 90)
        elif action == "F":
            pos += waypoint * value
        else:
            raise ValueError(f"Unknown action: {action}")
    return int(abs(pos.real) + abs(pos.imag))


if __name__ == "__main__":
    example = """F10
N3
F7
R90
F11"""
    assert solve(example) == 286, f"Expected 286, got {solve(example)}"

    data = get_data(day=12, year=2020)
    print(solve(data))
