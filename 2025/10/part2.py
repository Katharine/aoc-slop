import re
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from aocd import get_data


def parse_line(line: str):
    target = [int(x) for x in re.search(r"\{([\d,]+)\}", line).group(1).split(",")]
    buttons = []
    for m in re.finditer(r"\(([\d,]+)\)", line):
        buttons.append([int(idx) for idx in m.group(1).split(",")])
    return target, buttons


def min_presses_ilp(target: list[int], buttons: list[list[int]]) -> int:
    m = len(target)
    n = len(buttons)
    A = np.zeros((m, n), dtype=float)
    for j, btn in enumerate(buttons):
        for i in btn:
            A[i, j] += 1.0
    b = np.array(target, dtype=float)
    c = np.ones(n, dtype=float)
    res = milp(
        c=c,
        integrality=np.ones(n, dtype=int),
        bounds=Bounds(lb=np.zeros(n), ub=np.full(n, np.inf)),
        constraints=LinearConstraint(A, b, b),
    )
    if not res.success:
        raise ValueError(f"MILP failed: {res.message}")
    x = [int(round(v)) for v in res.x]
    assert all(v >= 0 for v in x), f"Negative presses: {x}"
    # Exact integer verification
    counts = [0] * m
    for j, cnt in enumerate(x):
        for i in buttons[j]:
            counts[i] += cnt
    assert counts == target, f"Mismatch: {counts} != {target}"
    return sum(x)


def solve(data: str) -> int:
    total = 0
    for line in data.strip().splitlines():
        if not line.strip():
            continue
        target, buttons = parse_line(line)
        total += min_presses_ilp(target, buttons)
    return total


if __name__ == "__main__":
    example = """\
[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}
[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}
[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}
"""
    ex_lines = example.strip().splitlines()
    assert min_presses_ilp(*parse_line(ex_lines[0])) == 10
    assert min_presses_ilp(*parse_line(ex_lines[1])) == 12
    assert min_presses_ilp(*parse_line(ex_lines[2])) == 11
    assert solve(example) == 33
    data = get_data(day=10, year=2025)
    print(solve(data))
