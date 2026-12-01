from aocd import get_data


def solve(data: str) -> int:
    horiz = 0
    depth = 0
    for line in data.splitlines():
        if not line.strip():
            continue
        cmd, val_str = line.split()
        val = int(val_str)
        if cmd == "forward":
            horiz += val
        elif cmd == "down":
            depth += val
        elif cmd == "up":
            depth -= val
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
    assert solve(example) == 150, f"Expected 150, got {solve(example)}"
    data = get_data(day=2, year=2021)
    print(solve(data))
