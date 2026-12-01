from aocd import get_data


def solve(data: str) -> int:
    horiz = 0
    depth = 0
    aim = 0
    for line in data.splitlines():
        if not line.strip():
            continue
        cmd, val_str = line.split()
        val = int(val_str)
        if cmd == "forward":
            horiz += val
            depth += aim * val
        elif cmd == "down":
            aim += val
        elif cmd == "up":
            aim -= val
        else:
            raise ValueError(f"Unknown command: {cmd}")
    return horiz * depth


if __name__ == "__main__":
    example = """\
forward 5
down 5
forward 8
up 3
down 8
forward 2
"""
    assert solve(example) == 900, f"Expected 900, got {solve(example)}"
    data = get_data(day=2, year=2021)
    print(solve(data))
