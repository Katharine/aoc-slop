import re
from aocd import get_data

MACHINE_RE = re.compile(
    r"Button A: X\+(\d+), Y\+(\d+)\s+"
    r"Button B: X\+(\d+), Y\+(\d+)\s+"
    r"Prize: X=(\d+), Y=(\d+)"
)


def parse_machines(text: str):
    return [tuple(map(int, m)) for m in MACHINE_RE.findall(text)]


def solve_machine(ax: int, ay: int, bx: int, by: int, px: int, py: int, max_presses: int | None = 100) -> int | None:
    det = ax * by - ay * bx
    if det != 0:
        num_a = px * by - py * bx
        num_b = ax * py - ay * px
        if num_a % det != 0 or num_b % det != 0:
            return None
        a = num_a // det
        b = num_b // det
        if a < 0 or b < 0:
            return None
        if max_presses is not None and (a > max_presses or b > max_presses):
            return None
        return 3 * a + b

    # Collinear fallback (bounded)
    best = None
    limit = max_presses if max_presses is not None else max(px // ax if ax else 0, py // ay if ay else 0)
    for a in range(limit + 1):
        rem_x = px - a * ax
        rem_y = py - a * ay
        if rem_x < 0 or rem_y < 0:
            break
        if bx != 0:
            if rem_x % bx != 0:
                continue
            b = rem_x // bx
            if b * by != rem_y:
                continue
        elif by != 0:
            if rem_x != 0 or rem_y % by != 0:
                continue
            b = rem_y // by
        else:
            continue
        if max_presses is not None and b > max_presses:
            continue
        cost = 3 * a + b
        if best is None or cost < best:
            best = cost
    return best


def solve(data: str) -> int:
    total = 0
    for machine in parse_machines(data):
        cost = solve_machine(*machine, max_presses=100)
        if cost is not None:
            total += cost
    return total


if __name__ == "__main__":
    data = get_data(day=13, year=2024)
    print(solve(data))
