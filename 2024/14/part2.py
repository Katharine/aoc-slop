import re
from statistics import pvariance
from aocd import get_data

ROBOT_RE = re.compile(r"p=(-?\d+),(-?\d+) v=(-?\d+),(-?\d+)")


def parse(data: str) -> list[tuple[int, int, int, int]]:
    robots = []
    for line in data.strip().splitlines():
        m = ROBOT_RE.fullmatch(line.strip())
        if not m:
            raise ValueError(f"Unrecognized line: {line!r}")
        robots.append(tuple(int(v) for v in m.groups()))
    return robots


def solve(data: str, width: int = 101, height: int = 103) -> int:
    robots = parse(data)
    tx = min(
        range(width),
        key=lambda t: pvariance((x + t * vx) % width for x, _, vx, _ in robots),
    )
    ty = min(
        range(height),
        key=lambda t: pvariance((y + t * vy) % height for _, y, _, vy in robots),
    )
    # Solve t ≡ tx (mod width) and t ≡ ty (mod height) via Chinese Remainder Theorem
    # (width=101 and height=103 are coprime).
    inv_w = pow(width, -1, height)
    return (tx + ((ty - tx) * inv_w % height) * width) % (width * height)


if __name__ == "__main__":
    data = get_data(day=14, year=2024)
    print(solve(data))
