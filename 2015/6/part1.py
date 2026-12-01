import re
import numpy as np
from aocd import get_data

LINE_RE = re.compile(r"^(turn on|turn off|toggle) (\d+),(\d+) through (\d+),(\d+)$")


def solve(data: str) -> int:
    grid = np.zeros((1000, 1000), dtype=bool)
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        m = LINE_RE.match(line)
        if not m:
            raise ValueError(f"Unrecognized instruction: {line!r}")
        cmd, x1, y1, x2, y2 = m.group(1), int(m.group(2)), int(m.group(3)), int(m.group(4)), int(m.group(5))
        x1, x2 = min(x1, x2), max(x1, x2)
        y1, y2 = min(y1, y2), max(y1, y2)
        if cmd == "turn on":
            grid[x1 : x2 + 1, y1 : y2 + 1] = True
        elif cmd == "turn off":
            grid[x1 : x2 + 1, y1 : y2 + 1] = False
        elif cmd == "toggle":
            grid[x1 : x2 + 1, y1 : y2 + 1] ^= True
    return int(grid.sum())


def main() -> None:
    assert solve("turn on 0,0 through 999,999") == 1_000_000
    assert solve("toggle 0,0 through 999,0") == 1_000
    assert solve("turn on 0,0 through 999,999\ntoggle 0,0 through 999,0\nturn off 499,499 through 500,500") == 998_996

    data = get_data(day=6, year=2015)
    print(solve(data))


if __name__ == "__main__":
    main()
