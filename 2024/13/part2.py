import re
from aocd import get_data

OFFSET = 10_000_000_000_000

MACHINE_RE = re.compile(
    r"Button A: X\+(\d+), Y\+(\d+)\s+"
    r"Button B: X\+(\d+), Y\+(\d+)\s+"
    r"Prize: X=(\d+), Y=(\d+)"
)


def parse_machines(text: str):
    return [tuple(map(int, m)) for m in MACHINE_RE.findall(text)]


def solve_machine(ax: int, ay: int, bx: int, by: int, px: int, py: int) -> int | None:
    px += OFFSET
    py += OFFSET
    det = ax * by - ay * bx
    if det == 0:
        raise ValueError("Collinear button vectors encountered")
    num_a = px * by - py * bx
    num_b = ax * py - ay * px
    if num_a % det != 0 or num_b % det != 0:
        return None
    a = num_a // det
    b = num_b // det
    if a < 0 or b < 0:
        return None
    assert a * ax + b * bx == px and a * ay + b * by == py
    return 3 * a + b


def solve(data: str) -> int:
    total = 0
    for machine in parse_machines(data):
        cost = solve_machine(*machine)
        if cost is not None:
            total += cost
    return total


if __name__ == "__main__":
    data = get_data(day=13, year=2024)
    print(solve(data))
