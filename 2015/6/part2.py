import re
import numpy as np
from aocd import get_data

LINE_RE = re.compile(r"^(turn on|turn off|toggle) (\d+),(\d+) through (\d+),(\d+)$")


def solve(data: str) -> int:
    grid = np.zeros((1000, 1000), dtype=np.int64)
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
        region = grid[x1 : x2 + 1, y1 : y2 + 1]
        if cmd == "turn on":
            region += 1
        elif cmd == "turn off":
            region -= 1
            np.maximum(region, 0, out=region)
        elif cmd == "toggle":
            region += 2
    return int(grid.sum())


def main() -> None:
    assert solve("turn on 0,0 through 0,0") == 1
    assert solve("toggle 0,0 through 999,999") == 2_000_000
    assert solve("turn off 0,0 through 9,9") == 0
    assert solve("turn on 0,0 through 1,1\nturn off 0,0 through 0,0\nturn off 0,0 through 0,0") == 3

    data = get_data(day=6, year=2015)
    print(solve(data))


if __name__ == "__main__":
    main()
