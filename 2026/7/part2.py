import re
from fractions import Fraction
from aocd import get_data

EXAMPLE_PART1 = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

EXAMPLE_CYCLE = """A is at 0,0
B is between A and C
C is +10,+20 from B
X is +1,-2 from B
"""

AT_RE = re.compile(r"^([A-Z]+) is at (-?\d+),(-?\d+)$")
FROM_RE = re.compile(r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$")
BETWEEN_RE = re.compile(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$")


def parse_rules(text: str) -> list[tuple]:
    rules = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if m := AT_RE.match(line):
            rules.append(("at", m[1], int(m[2]), int(m[3])))
        elif m := FROM_RE.match(line):
            rules.append(("from", m[1], int(m[2]), int(m[3]), m[4]))
        elif m := BETWEEN_RE.match(line):
            rules.append(("between", m[1], m[2], m[3]))
        else:
            raise ValueError(f"Unrecognized line: {line!r}")
    return rules


def solve_linear_system(rules: list[tuple], axis: int) -> dict[str, Fraction]:
    names = sorted(
        {r[1] for r in rules}
        | {r[4] for r in rules if r[0] == "from"}
        | {x for r in rules if r[0] == "between" for x in r[2:]}
    )
    idx = {n: i for i, n in enumerate(names)}

    rows: list[tuple[dict[int, Fraction], Fraction]] = []
    for rule in rules:
        if rule[0] == "at":
            _, name, cx, cy = rule
            rows.append(({idx[name]: Fraction(1)}, Fraction(cx if axis == 0 else cy)))
        elif rule[0] == "from":
            _, name, dx, dy, base = rule
            d = Fraction(dx if axis == 0 else dy)
            if name == base:
                if d != 0:
                    raise ValueError(f"Inconsistent self-reference on {name}")
            else:
                rows.append(({idx[name]: Fraction(1), idx[base]: Fraction(-1)}, d))
        else:
            _, name, a, b = rule
            row: dict[int, Fraction] = {}
            for col, coeff in ((idx[name], 2), (idx[a], -1), (idx[b], -1)):
                nv = row.get(col, Fraction(0)) + coeff
                if nv == 0:
                    row.pop(col, None)
                else:
                    row[col] = nv
            if row:
                rows.append((row, Fraction(0)))

    pivots: dict[int, tuple[dict[int, Fraction], Fraction]] = {}
    for row, rhs in rows:
        while row:
            c = min(row)
            if c in pivots:
                prow, prhs = pivots[c]
                factor = row[c]
                for pc, pv in prow.items():
                    nv = row.get(pc, Fraction(0)) - factor * pv
                    if nv == 0:
                        row.pop(pc, None)
                    else:
                        row[pc] = nv
                rhs -= factor * prhs
            else:
                inv = Fraction(1) / row[c]
                row = {k: v * inv for k, v in row.items()}
                rhs *= inv
                pivots[c] = (row, rhs)
                break
        else:
            if rhs != 0:
                raise ValueError("Inconsistent linear system")

    for c in sorted(pivots.keys(), reverse=True):
        row, rhs = pivots[c]
        new_row: dict[int, Fraction] = {c: Fraction(1)}
        new_rhs = rhs
        for oc, ov in row.items():
            if oc == c:
                continue
            if oc in pivots:
                orow, orhs = pivots[oc]
                new_rhs -= ov * orhs
                for k, kv in orow.items():
                    if k != oc:
                        nv = new_row.get(k, Fraction(0)) - ov * kv
                        if nv == 0:
                            new_row.pop(k, None)
                        else:
                            new_row[k] = nv
            else:
                nv = new_row.get(oc, Fraction(0)) + ov
                if nv == 0:
                    new_row.pop(oc, None)
                else:
                    new_row[oc] = nv
        pivots[c] = (new_row, new_rhs)

    solved: dict[str, Fraction] = {}
    for name, col in idx.items():
        if col in pivots and len(pivots[col][0]) == 1:
            solved[name] = pivots[col][1]
    return solved


def solve(text: str, target: str = "X") -> str:
    rules = parse_rules(text)
    xs = solve_linear_system(rules, 0)
    ys = solve_linear_system(rules, 1)
    x = xs[target]
    y = ys[target]
    assert x.denominator == 1 and y.denominator == 1, f"Non-integer coordinate: {x}, {y}"
    return f"{x.numerator},{y.numerator}"


if __name__ == "__main__":
    assert solve(EXAMPLE_PART1, "SHOVEL") == "10185,13797"
    assert solve(EXAMPLE_CYCLE, "X") == "11,18"

    data = get_data(day=7, year=2026)
    rules = parse_rules(data)
    xs = solve_linear_system(rules, 0)
    ys = solve_linear_system(rules, 1)
    assert f"{xs['SHOVEL']},{ys['SHOVEL']}" == "11165,19104"

    # Verify all solved coordinates satisfy every rule whose variables are all solved
    for rule in rules:
        if rule[0] == "at":
            _, name, cx, cy = rule
            assert xs[name] == cx and ys[name] == cy
        elif rule[0] == "from":
            _, name, dx, dy, base = rule
            if name in xs and base in xs:
                assert xs[name] - xs[base] == dx and ys[name] - ys[base] == dy
        else:
            _, name, a, b = rule
            if name in xs and a in xs and b in xs:
                assert 2 * xs[name] == xs[a] + xs[b] and 2 * ys[name] == ys[a] + ys[b]

    print(solve(data, "X"))
